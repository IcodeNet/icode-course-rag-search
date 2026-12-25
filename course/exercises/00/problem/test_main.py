"""Tests for Start here. They use the invented hotel's needs only."""

import pytest

from main import KINDS, NEEDS, kind_for, plan


def test_finding_documents_is_search():
    assert kind_for("find the documents that answer a question") == "search"


def test_an_answer_with_its_sources_is_a_grounded_answer():
    assert kind_for("an answer written from the documents, with its sources") == "grounded answers"


def test_proof_that_it_stays_right_is_measuring_and_upkeep():
    assert kind_for("proof that search and answers are right, and stay right") == "measuring and upkeep"


def test_an_unknown_need_is_an_error():
    with pytest.raises(ValueError, match="Unknown need: a new logo"):
        kind_for("a new logo")


def test_the_plan_groups_the_hotel_needs():
    assert plan(NEEDS) == {
        "search": [
            "Staff type 'dog' and find the pets policy, even though it says 'dogs'",
            "Find the right paragraph of a long guest handbook, not the whole handbook",
        ],
        "grounded answers": [
            "Reply to a guest's question about refunds, quoting the policy it comes from",
            "Say 'I don't know' when no document answers the question",
        ],
        "measuring and upkeep": [
            "Show, with numbers, that search finds the right policy for most questions",
            "Stop answering from last year's prices once the price list changes",
        ],
    }


def test_every_part_is_in_the_plan_even_when_empty():
    assert plan({"Find the spa price list": "find the documents that answer a question"}) == {
        "search": ["Find the spa price list"],
        "grounded answers": [],
        "measuring and upkeep": [],
    }
    assert list(plan({})) == list(KINDS.values())
