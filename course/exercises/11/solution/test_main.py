"""Tests for lesson 1. They use the invented documents and golden set only, and need no model and no network."""

import math

import pytest

from course_support.documents import DOCUMENTS, GOLDEN_SET
from main import bm25_scores, evaluate, recall_at_k, reciprocal_rank, search, tokenise

# The worked example of the lesson: four short documents, already split into words.
EXAMPLE = [
    ["pool", "towels", "reception"],
    ["pool", "pool", "open", "early"],
    ["gym", "open", "late"],
    ["breakfast", "served", "daily", "early"],
]


def test_tokenise_lower_cases_splits_and_drops_stop_words():
    assert tokenise("Check-in opens at 3 pm.") == ["check", "opens", "3", "pm"]
    assert tokenise("What is the Wi-Fi password?") == ["wi", "fi", "password"]
    assert tokenise("") == []


def test_bm25_matches_the_worked_example():
    scores = bm25_scores(["pool", "towels"], EXAMPLE)
    assert scores == pytest.approx([2.014872, 0.916263, 0.0, 0.0], abs=1e-6)


def test_a_rare_word_counts_for_more_than_a_common_one():
    # "towels" is in one document of four, "pool" in two: the same single mention is worth more for "towels".
    towels, pool = bm25_scores(["towels"], EXAMPLE)[0], bm25_scores(["pool"], EXAMPLE)[0]
    assert towels == pytest.approx(1.278702, abs=1e-6)
    assert pool == pytest.approx(0.736170, abs=1e-6)
    assert towels > pool


def test_a_repeated_query_word_is_counted_once():
    assert bm25_scores(["pool", "pool"], EXAMPLE) == bm25_scores(["pool"], EXAMPLE)


def test_k1_and_b_change_the_score_as_the_formula_says():
    # With k1 = 0, repeats stop counting: each matching word is worth its idf alone.
    assert bm25_scores(["pool"], EXAMPLE, k1=0)[1] == pytest.approx(math.log(2))
    # With b = 0, length is ignored: two mentions of "pool" score the same in a short or a long document.
    short, long = bm25_scores(["pool"], [["pool", "pool"], ["pool", "pool", "gym", "open", "late", "daily"]], b=0)
    assert short == pytest.approx(long)


def test_no_documents_gives_no_scores():
    assert bm25_scores(["pool"], []) == []


def test_search_ranks_the_hotel_documents_best_first():
    assert search("What time is check-out?")[:3] == ["D01", "D02", "D12"]
    assert search("What is the Wi-Fi password?") == ["D07"]


def test_search_returns_nothing_when_no_word_matches():
    assert search("Can I bring my dog?") == []


def test_every_search_result_is_a_document_id():
    ids = {document.id for document in DOCUMENTS}
    for question, _ in GOLDEN_SET:
        assert set(search(question)) <= ids


def test_recall_at_k_is_the_share_of_right_documents_in_the_top_k():
    assert recall_at_k(["D04", "D06", "D01"], frozenset({"D04", "D06"})) == 1.0
    assert recall_at_k(["D06", "D05", "D08", "D04"], frozenset({"D04", "D06"})) == 0.5
    assert recall_at_k(["D06", "D05", "D08", "D04"], frozenset({"D04", "D06"}), k=4) == 1.0
    assert recall_at_k([], frozenset({"D04"})) == 0.0


def test_recall_needs_at_least_one_right_document():
    with pytest.raises(ValueError, match="at least one relevant document"):
        recall_at_k(["D01"], frozenset())


def test_reciprocal_rank_rewards_the_first_right_document_by_its_place():
    assert reciprocal_rank(["D07"], frozenset({"D07"})) == 1.0
    assert reciprocal_rank(["D01", "D02", "D12"], frozenset({"D12"})) == pytest.approx(1 / 3)
    assert reciprocal_rank(["D01", "D02"], frozenset({"D12"})) == 0.0


def test_evaluate_averages_over_the_golden_set():
    golden = [("a", frozenset({"D01"})), ("b", frozenset({"D02"}))]
    answers = {"a": ["D01"], "b": ["D05", "D02"]}
    found = evaluate(lambda question: answers[question], golden)
    assert found["recall"] == 1.0
    assert found["mrr"] == pytest.approx((1 + 1 / 2) / 2)
    assert found["questions"] == [("a", ["D01"]), ("b", ["D05", "D02"])]


def test_bm25_on_the_golden_set():
    found = evaluate(search, GOLDEN_SET)
    assert found["recall"] == pytest.approx(9.5 / 12)
    assert found["mrr"] == pytest.approx(10 / 12)
