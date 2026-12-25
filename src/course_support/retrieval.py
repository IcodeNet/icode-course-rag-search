"""The course's reference keyword search and its scores, for the lessons that build on lesson 1.

Lesson 1 asks you to write these yourself: finish it before you read this file. Later lessons import them from here,
so that each lesson works on its own idea (embeddings, chunks, fusion) on top of a keyword search that is known to
be right. A repository test checks that this search gives the same scores on the golden set as lesson 1 describes.
"""

import math
import re
from collections import Counter
from collections.abc import Callable, Sequence

# Common words that say little about what a question is about. A short list, chosen by hand for this course.
STOP_WORDS = frozenset(
    "a an and are at be by can do does for from how i if in is it my of on or the there to what when who will with "
    "you your".split()
)
# BM25's settings: the defaults of Lucene and Azure AI Search, a widely used starting point (lesson 1 explains them).
K1 = 1.2
B = 0.75
# How many results are read from the top. A choice: a model is given the top three passages.
TOP_K = 3


def tokenise(text: str) -> list[str]:
    """Lower-case words made of letters and digits, without the STOP_WORDS."""
    return [word for word in re.findall(r"[a-z0-9]+", text.lower()) if word not in STOP_WORDS]


def bm25_scores(query: list[str], documents: Sequence[list[str]], k1: float = K1, b: float = B) -> list[float]:
    """One BM25 score per document (each a list of words) for the distinct words of `query`."""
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
            if tf:
                n = containing[word]
                idf = math.log(1 + (count - n + 0.5) / (n + 0.5))
                score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * len(words) / average_length))
        scores.append(score)
    return scores


def bm25_search(question: str, items: Sequence[tuple[str, str]]) -> list[str]:
    """The ids of `items`, a list of (id, text), that share a word with `question`, best first; ties by smaller id."""
    scores = bm25_scores(tokenise(question), [tokenise(text) for _, text in items])
    found = [(score, item_id) for score, (item_id, _) in zip(scores, items, strict=True) if score > 0]
    return [item_id for _, item_id in sorted(found, key=lambda pair: (-pair[0], pair[1]))]


def recall_at_k(ranked: list[str], relevant: frozenset[str], k: int = TOP_K) -> float:
    """The share of the `relevant` ids that are in the first `k` of `ranked`."""
    if not relevant:
        raise ValueError("A question needs at least one relevant document")
    return len(relevant & set(ranked[:k])) / len(relevant)


def reciprocal_rank(ranked: list[str], relevant: frozenset[str]) -> float:
    """1 / the place of the first relevant id in `ranked`, or 0.0 when none is there."""
    for position, item_id in enumerate(ranked, start=1):
        if item_id in relevant:
            return 1 / position
    return 0.0


def evaluate(search: Callable[[str], list[str]], golden: list[tuple[str, frozenset[str]]], k: int = TOP_K) -> dict:
    """Average recall@k and reciprocal rank (MRR) of `search` over `golden`, with each question's ranked ids."""
    results = [(question, search(question)) for question, _ in golden]
    pairs = list(zip(results, golden, strict=True))
    return {
        "recall": sum(recall_at_k(ranked, relevant, k) for (_, ranked), (_, relevant) in pairs) / len(golden),
        "mrr": sum(reciprocal_rank(ranked, relevant) for (_, ranked), (_, relevant) in pairs) / len(golden),
        "questions": results,
    }
