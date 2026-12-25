"""Lesson 2: search by similarity with embeddings, measured on the golden set and compared with BM25.

Run it with `python main.py` to use the course's stand-in embeddings: hashed character trigrams, worked out in
numpy, the same on every computer, with no model needed. Run `python main.py --live` to use a real embedding model
through Ollama, on your own computer, after `npm run local-model` (in the `course` folder) has made it ready. Every
document and question is invented.
"""

import json
import sys
import urllib.error
import urllib.request
import zlib
from collections.abc import Callable

import numpy as np

from course_support.documents import DOCUMENTS, GOLDEN_SET
from course_support.live import EMBEDDING_MODEL, OLLAMA_URL, TIMEOUT_SECONDS
from course_support.retrieval import TOP_K, bm25_search, evaluate, tokenise

# The stand-in cuts each word into pieces of NGRAM letters. A choice: three letters ("trigrams") are short enough that
# "dog" and "dogs" share most of their pieces, and long enough that unrelated words share few.
NGRAM = 3
# How many numbers each stand-in embedding has. A choice: enough slots that two different pieces seldom land in the
# same one for documents this small, and few enough to print and check by hand.
DIMENSIONS = 1024


def char_ngrams(word: str, n: int = NGRAM) -> list[str]:
    """Return the pieces of `n` letters of `word`, after adding "<" before it and ">" after it, in order.

    "dog" gives ["<do", "dog", "og>"]. The marks let a piece at the start or the end of a word differ from the same
    letters in the middle. A word too short for one piece gives the whole marked word: "a" gives ["<a>"] when n is 3.
    """
    marked = f"<{word}>"
    if len(marked) <= n:
        return [marked]
    return [marked[i : i + n] for i in range(len(marked) - n + 1)]


def embed(text: str, dimensions: int = DIMENSIONS) -> np.ndarray:
    """Return the stand-in embedding of `text`: a numpy array of `dimensions` numbers, of length 1, or all zeros.

    For every piece of every word of `tokenise(text)`, add 1 to the slot `zlib.crc32(piece.encode()) % dimensions`.
    Then divide the array by its length (`np.linalg.norm`), so that every embedding has length 1. A text with no words
    gives all zeros.
    """
    vector = np.zeros(dimensions)
    for word in tokenise(text):
        for piece in char_ngrams(word):
            vector[zlib.crc32(piece.encode()) % dimensions] += 1
    length = np.linalg.norm(vector)
    return vector / length if length else vector


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Return the cosine similarity of `a` and `b`: their dot product divided by the product of their lengths.

    It is 1 when they point the same way and 0 when they share nothing. When either has length 0, return 0.0.
    """
    lengths = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / lengths) if lengths else 0.0


def rank_by_similarity(query: np.ndarray, vectors: np.ndarray, ids: list[str]) -> list[tuple[str, float]]:
    """Return every (id, cosine similarity with `query`), from the most similar down; equal ones by the smaller id.

    `vectors` holds one embedding per row, in the order of `ids`.
    """
    scored = [(item_id, cosine(query, vector)) for item_id, vector in zip(ids, vectors, strict=True)]
    return sorted(scored, key=lambda pair: (-pair[1], pair[0]))


def ollama_embed(texts: list[str]) -> np.ndarray:
    """Ask the local embedding model, through Ollama's embed API, for one embedding per text, as rows of an array."""
    body = {"model": EMBEDDING_MODEL, "input": texts}
    request = urllib.request.Request(
        f"{OLLAMA_URL}/api/embed", data=json.dumps(body).encode(), headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return np.array(json.loads(response.read())["embeddings"], dtype=float)


def stand_in_embed(texts: list[str]) -> np.ndarray:
    """The stand-in for a model: one stand-in embedding per text, as rows of an array."""
    return np.array([embed(text) for text in texts])


def semantic_search(embed_many: Callable[[list[str]], np.ndarray]) -> Callable[[str], list[str]]:
    """Embed every document once, and return a search that ranks them by similarity with each question."""
    ids = [document.id for document in DOCUMENTS]
    vectors = embed_many([document.searchable for document in DOCUMENTS])

    def search(question: str) -> list[str]:
        return [item_id for item_id, _ in rank_by_similarity(embed_many([question])[0], vectors, ids)]

    return search


def main() -> None:
    live = "--live" in sys.argv[1:]
    source = f"{EMBEDDING_MODEL} through Ollama" if live else "the stand-in (hashed character trigrams, no model)"
    print(f"Embeddings from: {source}\n")
    items = [(document.id, document.searchable) for document in DOCUMENTS]
    keyword = evaluate(lambda question: bm25_search(question, items), GOLDEN_SET)
    try:
        meaning = evaluate(semantic_search(ollama_embed if live else stand_in_embed), GOLDEN_SET)
    except urllib.error.URLError:
        sys.exit(
            f"Ollama does not answer on {OLLAMA_URL}. In the course folder, run `npm run local-model`, then try again."
        )
    for (question, by_words), (_, by_meaning), (_, relevant) in zip(
        keyword["questions"], meaning["questions"], GOLDEN_SET, strict=True
    ):
        words_top, meaning_top = by_words[:TOP_K], by_meaning[:TOP_K]
        if bool(relevant & set(words_top)) != bool(relevant & set(meaning_top)):
            print(f"{question}\n  BM25: {', '.join(words_top) or 'nothing'}    embeddings: {', '.join(meaning_top)}")
    print(f"\n{'':12}recall@{TOP_K}   MRR")
    print(f"{'BM25':12}{keyword['recall']:8.2f}{keyword['mrr']:7.2f}")
    print(f"{'embeddings':12}{meaning['recall']:8.2f}{meaning['mrr']:7.2f}")


if __name__ == "__main__":
    main()
