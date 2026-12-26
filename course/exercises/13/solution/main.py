"""Step 1.3: cut long documents into chunks in three ways, and compare them on whether the answer lands in one chunk.

Run it with `python main.py`. It needs no model and no network: chunks are found with the course's BM25 search.
Every document and question is invented.
"""

from collections.abc import Callable

from course_support.handbook import CHUNK_QUESTIONS, LONG_DOCUMENTS
from course_support.retrieval import TOP_K, bm25_search

# Fixed-size chunks hold CHUNK_WORDS words. A choice: about two sentences of these documents, small enough to point
# at one answer, large enough to hold a whole one.
CHUNK_WORDS = 30
# How many words each fixed-size chunk repeats from the one before. A choice: a third of a chunk, enough to hold an
# answer of up to ten words whole on one side of every cut.
OVERLAP_WORDS = 10
# The longest chunk that section chunking keeps; a longer section is cut into fixed-size pieces of this length. A
# choice: the longest section of these documents, 79 words, fits, so here no section is cut.
SECTION_MAX_WORDS = 80
# The most words, on average, that a strategy may pass on with its top chunks. A choice: the planned lesson on
# grounded answers puts the top chunks in a prompt for a small local model, which answers faster, and loses its way
# less, with a short prompt.
WORD_BUDGET = 150


def words_of(text: str) -> list[str]:
    """The words of `text`, split on spaces and new lines, without the "##" marks that start a heading."""
    return [word for word in text.split() if word != "##"]


def fixed_size_chunks(text: str, size: int = CHUNK_WORDS, overlap: int = 0) -> list[str]:
    """Cut the words of `text` (`words_of`) into chunks of `size` words, each repeating `overlap` words of the last.

    Each chunk is its words joined by single spaces. The first starts at word 0, and each next one starts
    `size - overlap` words later; the last one may be shorter, and stops at the end of the text. Text with no words
    gives []. Raise `ValueError("size must be at least 1 and overlap between 0 and size - 1")` otherwise.
    """
    if size < 1 or not 0 <= overlap < size:
        raise ValueError("size must be at least 1 and overlap between 0 and size - 1")
    words = words_of(text)
    chunks = []
    for start in range(0, len(words), size - overlap):
        chunks.append(" ".join(words[start : start + size]))
        if start + size >= len(words):
            break
    return chunks


def section_chunks(text: str, max_words: int = SECTION_MAX_WORDS) -> list[str]:
    """Cut `text` at its headings: one chunk per section, the heading and its paragraphs, words joined by spaces.

    A section starts at a line that begins with "## " and runs to the next one. Text before the first heading is a
    section of its own, if it has any words. A section longer than `max_words` words is cut with
    `fixed_size_chunks(section, max_words)`, with no overlap.
    """
    sections: list[list[str]] = [[]]
    for line in text.splitlines():
        if line.startswith("## "):
            sections.append([])
        sections[-1].append(line)
    chunks = []
    for lines in sections:
        section = "\n".join(lines)
        if len(words_of(section)) > max_words:
            chunks.extend(fixed_size_chunks(section, max_words))
        elif words_of(section):
            chunks.append(" ".join(words_of(section)))
    return chunks


def contains_answer(chunk: str, answer: str) -> bool:
    """True when `chunk` holds the words of `answer` whole and in order, ignoring capital letters and extra spaces."""
    return " ".join(answer.lower().split()) in " ".join(chunk.lower().split())


def measure(chunks: list[tuple[str, str]], questions: list[tuple[str, str]], k: int = TOP_K) -> dict:
    """Search `chunks`, a list of (id, text), for each question with `bm25_search`, and look at the top `k` chunks.

    Return {"hit_rate": the share of questions whose top k hold a chunk that contains the answer, "first": the share
    whose first chunk contains it, "words": the average number of words in the top k chunks, over the questions}.
    With no questions, all three are 0.0.
    """
    if not questions:
        return {"hit_rate": 0.0, "first": 0.0, "words": 0.0}
    text_of = dict(chunks)
    hits = firsts = words = 0
    for question, answer in questions:
        top = bm25_search(question, chunks)[:k]
        hits += any(contains_answer(text_of[chunk_id], answer) for chunk_id in top)
        firsts += bool(top) and contains_answer(text_of[top[0]], answer)
        words += sum(len(text_of[chunk_id].split()) for chunk_id in top)
    count = len(questions)
    return {"hit_rate": hits / count, "first": firsts / count, "words": words / count}


def choose(results: dict[str, dict], budget: float = WORD_BUDGET) -> str | None:
    """Return the name of the strategy to keep, from {name: {"hit_rate": ..., "words": ...}}, or None.

    Only strategies whose "words" is at most `budget` count. Among them, keep the highest hit rate; when two are
    equal, the one with fewer words. When none fits the budget, return None.
    """
    fits = [name for name in results if results[name]["words"] <= budget]
    if not fits:
        return None
    return min(fits, key=lambda name: (-results[name]["hit_rate"], results[name]["words"]))


# The ways to cut a document, each a function from its text to its chunks.
STRATEGIES: dict[str, Callable[[str], list[str]]] = {
    "whole documents": lambda text: [" ".join(words_of(text))],
    f"fixed {CHUNK_WORDS} words": lambda text: fixed_size_chunks(text, CHUNK_WORDS),
    f"fixed {CHUNK_WORDS} words, overlap {OVERLAP_WORDS}": lambda text: fixed_size_chunks(
        text, CHUNK_WORDS, OVERLAP_WORDS
    ),
    "sections": lambda text: section_chunks(text, SECTION_MAX_WORDS),
}


def chunk_all(strategy: Callable[[str], list[str]]) -> list[tuple[str, str]]:
    """Cut every long document with `strategy`, and give each chunk an id such as "spa-2" (the document, its place)."""
    return [
        (f"{doc_id}-{place}", chunk)
        for doc_id, _, text in LONG_DOCUMENTS
        for place, chunk in enumerate(strategy(text), start=1)
    ]


def main() -> None:
    print(f"{len(LONG_DOCUMENTS)} documents, {len(CHUNK_QUESTIONS)} questions, top {TOP_K} chunks per question\n")
    print(f"{'strategy':28}{'chunks':>7}{'in first':>10}{f'in top {TOP_K}':>10}{'words sent':>12}")
    results = {}
    for name, strategy in STRATEGIES.items():
        chunks = chunk_all(strategy)
        results[name] = measure(chunks, CHUNK_QUESTIONS)
        found = results[name]
        print(f"{name:28}{len(chunks):>7}{found['first']:>10.0%}{found['hit_rate']:>10.0%}{found['words']:>12.0f}")
    keep = choose(results)
    print(f"\nKeep: {keep or 'none'}, the best answer rate within {WORD_BUDGET} words.")


if __name__ == "__main__":
    main()
