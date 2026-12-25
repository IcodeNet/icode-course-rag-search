"""Tests for the reference keyword search that lessons 2 onwards build on."""

import pytest

from course_support.documents import DOCUMENTS, GOLDEN_SET
from course_support.retrieval import bm25_scores, bm25_search, evaluate, recall_at_k, reciprocal_rank, tokenise

ITEMS = [(document.id, document.searchable) for document in DOCUMENTS]


def test_tokenise_drops_stop_words_and_punctuation():
    assert tokenise("Check-in opens at 3 pm.") == ["check", "opens", "3", "pm"]


def test_bm25_gives_the_worked_example_of_lesson_1():
    example = [["pool", "towels", "reception"], ["pool", "pool", "open", "early"], ["gym", "open", "late"]]
    example.append(["breakfast", "served", "daily", "early"])
    assert bm25_scores(["pool", "towels"], example) == pytest.approx([2.014872, 0.916263, 0.0, 0.0], abs=1e-6)


def test_the_golden_set_scores_what_lesson_1_reports():
    found = evaluate(lambda question: bm25_search(question, ITEMS), GOLDEN_SET)
    assert found["recall"] == pytest.approx(9.5 / 12)
    assert found["mrr"] == pytest.approx(10 / 12)


def test_ties_are_broken_by_the_smaller_id():
    assert bm25_search("pool", [("B", "pool"), ("A", "pool")]) == ["A", "B"]


def test_the_scores_of_one_question():
    assert recall_at_k(["D06", "D05", "D04"], frozenset({"D04", "D06"})) == 1.0
    assert reciprocal_rank(["D05", "D06"], frozenset({"D06"})) == 0.5
    with pytest.raises(ValueError):
        recall_at_k(["D01"], frozenset())
