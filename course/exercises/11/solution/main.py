"""Step 1.1: keyword search with BM25, written by hand, and measured on a golden set of guests' questions.

Run it with `python main.py`. It needs no model and no network. Every document and question is invented.
"""

import math
import re
from collections import Counter
from collections.abc import Callable

from course_support.documents import DOCUMENTS, GOLDEN_SET

# Common words that say little about what a question is about. Removing them stops "the" and "is" from making a
# document look relevant. A short list, chosen by hand for this course; real search engines ship longer ones.
STOP_WORDS = frozenset(
    "a an and are at be by can do does for from how i if in is it my of on or the there to what when who will with "
    "you your".split()
)

# BM25's two settings. K1 says how fast the score stops growing when a word repeats: the second mention of a word adds
# less than the first. B says how much a long document is held back: 0 ignores length, 1 corrects for it in full.
# These are the values that Lucene and Azure AI Search use by default, a widely used starting point.
K1 = 1.2
B = 0.75

# How many results a person, or a model, reads from the top of the list. A choice: the planned lesson on grounded
# answers puts the top three passages in front of the model, so a document that is not in the top three is as good as
# not found.
TOP_K = 3


def tokenise(text: str) -> list[str]:
    """Split `text` into lower-case words (runs of letters and digits), and drop the STOP_WORDS.

    "Check-in opens at 3 pm." gives ["check", "opens", "3", "pm"]: "in" and "at" are stop words.
    """
    return [word for word in re.findall(r"[a-z0-9]+", text.lower()) if word not in STOP_WORDS]


def bm25_scores(query: list[str], documents: list[list[str]], k1: float = K1, b: float = B) -> list[float]:
    """Return one BM25 score per document in `documents` (each a list of words) for the words of `query`.

    For each distinct query word w that occurs in n of the N documents:
        idf(w) = ln(1 + (N - n + 0.5) / (n + 0.5))
    and for a document d of length |d| words, where tf is how often w occurs in d and avgdl is the average length:
        score(d) += idf(w) * tf * (k1 + 1) / (tf + k1 * (1 - b + b * |d| / avgdl))
    A document with none of the query words scores 0. With no documents, return [].
    """
    if not documents:
        return []
    count = len(documents)
    average_length = sum(len(words) for words in documents) / count
    containing = Counter(word for words in documents for word in set(words))
    scores = []
    for words in documents:
        frequency = Counter(words)
        score = 0.0
        for word in set(query):
            tf = frequency[word]
            if tf == 0:
                continue
            n = containing[word]
            idf = math.log(1 + (count - n + 0.5) / (n + 0.5))
            score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(words) / average_length))
        scores.append(score)
    return scores


def search(question: str) -> list[str]:
    """Return the ids of the DOCUMENTS that match `question`, best first.

    Score each document's `searchable` text with bm25_scores, keep only scores above 0, and sort from the highest
    score down. When two scores are equal, the smaller id comes first, so the order is the same on every computer.
    """
    scores = bm25_scores(tokenise(question), [tokenise(document.searchable) for document in DOCUMENTS])
    found = [(score, document.id) for score, document in zip(scores, DOCUMENTS, strict=True) if score > 0]
    return [doc_id for score, doc_id in sorted(found, key=lambda pair: (-pair[0], pair[1]))]


def recall_at_k(ranked: list[str], relevant: frozenset[str], k: int = TOP_K) -> float:
    """Return the share of the `relevant` ids that are in the first `k` of `ranked`, from 0 to 1.

    Raise `ValueError("A question needs at least one relevant document")` when `relevant` is empty.
    """
    if not relevant:
        raise ValueError("A question needs at least one relevant document")
    return len(relevant & set(ranked[:k])) / len(relevant)


def reciprocal_rank(ranked: list[str], relevant: frozenset[str]) -> float:
    """Return 1 / the position of the first relevant id in `ranked` (1 for the first place), or 0.0 when none is."""
    for position, doc_id in enumerate(ranked, start=1):
        if doc_id in relevant:
            return 1 / position
    return 0.0


def evaluate(search_fn: Callable[[str], list[str]], golden: list[tuple[str, frozenset[str]]]) -> dict:
    """Run `search_fn` on every question of `golden`, and return the averages and each question's result.

    {"recall": the average recall_at_k, "mrr": the average reciprocal_rank (the mean reciprocal rank),
     "questions": [(question, ranked ids), ...]}.
    """
    results = [(question, search_fn(question)) for question, _ in golden]
    count = len(golden)
    return {
        "recall": sum(recall_at_k(r, rel) for (_, r), (_, rel) in zip(results, golden, strict=True)) / count,
        "mrr": sum(reciprocal_rank(r, rel) for (_, r), (_, rel) in zip(results, golden, strict=True)) / count,
        "questions": results,
    }


def main() -> None:
    found = evaluate(search, GOLDEN_SET)
    print(f"BM25 on {len(DOCUMENTS)} documents and {len(GOLDEN_SET)} questions\n")
    for (question, ranked), (_, relevant) in zip(found["questions"], GOLDEN_SET, strict=True):
        place = next((i for i, doc_id in enumerate(ranked, start=1) if doc_id in relevant), None)
        where = f"first right document at place {place}" if place else "no right document found"
        print(f"{question}\n  top {TOP_K}: {', '.join(ranked[:TOP_K]) or 'nothing'}; {where}")
    print(f"\nrecall@{TOP_K}: {found['recall']:.2f}    MRR: {found['mrr']:.2f}")


if __name__ == "__main__":
    main()
