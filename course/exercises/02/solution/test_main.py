"""Tests for lesson 2. They use the invented documents and the stand-in embeddings only, and need no model."""

import zlib

import numpy as np
import pytest

from course_support.documents import DOCUMENTS, GOLDEN_SET
from course_support.retrieval import evaluate
from main import DIMENSIONS, char_ngrams, cosine, embed, rank_by_similarity, semantic_search, stand_in_embed


def test_a_word_is_cut_into_marked_pieces_of_three_letters():
    assert char_ngrams("dog") == ["<do", "dog", "og>"]
    assert char_ngrams("dogs") == ["<do", "dog", "ogs", "gs>"]


def test_a_short_word_is_one_piece():
    assert char_ngrams("a") == ["<a>"]
    assert char_ngrams("pm", n=5) == ["<pm>"]


def test_an_embedding_counts_pieces_in_hashed_slots_and_has_length_1():
    vector = embed("dog")
    assert vector.shape == (DIMENSIONS,)
    assert np.linalg.norm(vector) == pytest.approx(1.0)
    for piece in ["<do", "dog", "og>"]:
        assert vector[zlib.crc32(piece.encode()) % DIMENSIONS] == pytest.approx(1 / np.sqrt(3))
    assert np.count_nonzero(vector) == 3


def test_stop_words_and_empty_text_give_no_pieces():
    assert np.array_equal(embed(""), np.zeros(DIMENSIONS))
    assert np.array_equal(embed("What is the"), np.zeros(DIMENSIONS))


def test_the_same_text_always_gives_the_same_embedding():
    assert np.array_equal(embed("Late check-out"), embed("Late check-out"))


def test_cosine_of_the_worked_example():
    # "dog" and "dogs" share two pieces of three and four: 2 / (sqrt(3) * sqrt(4)).
    assert cosine(embed("dog"), embed("dogs")) == pytest.approx(2 / (np.sqrt(3) * 2))
    assert cosine(embed("dog"), embed("dog")) == pytest.approx(1.0)


def test_cosine_ignores_length_and_is_zero_for_nothing_in_common():
    a = np.array([1.0, 2.0, 0.0])
    assert cosine(a, 3 * a) == pytest.approx(1.0)
    assert cosine(a, np.array([0.0, 0.0, 5.0])) == 0.0
    assert cosine(a, np.zeros(3)) == 0.0


def test_rank_by_similarity_lists_every_id_most_similar_first():
    vectors = np.array([[1.0, 0.0], [0.6, 0.8], [1.0, 0.0]])
    ranked = rank_by_similarity(np.array([1.0, 0.0]), vectors, ["C", "B", "A"])
    assert [item_id for item_id, _ in ranked] == ["A", "C", "B"]
    assert [round(similarity, 6) for _, similarity in ranked] == [1.0, 1.0, 0.6]


def test_semantic_search_finds_the_refunds_policy_that_bm25_misses():
    search = semantic_search(stand_in_embed)
    assert search("Will I get my money back if I cancel?")[0] == "D03"
    assert len(search("Will I get my money back if I cancel?")) == len(DOCUMENTS)


def test_the_stand_in_misses_the_dog_question_on_spelling():
    # "bring" shares "ing" pieces with "smoking" and "parking": the pets policy comes fifth.
    assert semantic_search(stand_in_embed)("Can I bring my dog?").index("D04") == 4


def test_the_stand_in_on_the_golden_set():
    found = evaluate(semantic_search(stand_in_embed), GOLDEN_SET)
    assert found["recall"] == pytest.approx(10.5 / 12)
    assert found["mrr"] == pytest.approx((10 + 1 / 5 + 1) / 12)
