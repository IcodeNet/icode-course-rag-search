"""Tests for lesson 3. They use the invented long documents only, and need no model and no network."""

import pytest

from course_support.handbook import CHUNK_QUESTIONS, LONG_DOCUMENTS
from main import STRATEGIES, choose, chunk_all, contains_answer, fixed_size_chunks, measure, section_chunks

TEN = " ".join(f"w{number}" for number in range(1, 11))


def test_fixed_size_chunks_without_overlap():
    assert fixed_size_chunks(TEN, 4) == ["w1 w2 w3 w4", "w5 w6 w7 w8", "w9 w10"]


def test_fixed_size_chunks_with_overlap_repeat_the_end_of_the_last_chunk():
    assert fixed_size_chunks(TEN, 4, 2) == ["w1 w2 w3 w4", "w3 w4 w5 w6", "w5 w6 w7 w8", "w7 w8 w9 w10"]


def test_fixed_size_chunks_stop_at_the_end_and_skip_heading_marks():
    assert fixed_size_chunks("## Spa\n\nOpen daily.", 5) == ["Spa Open daily."]
    assert fixed_size_chunks("", 5) == []


def test_fixed_size_chunks_refuse_impossible_settings():
    for size, overlap in [(0, 0), (4, 4), (4, -1)]:
        with pytest.raises(ValueError, match="size must be at least 1"):
            fixed_size_chunks(TEN, size, overlap)


def test_section_chunks_keep_each_heading_with_its_paragraphs():
    text = "Welcome.\n\n## Spa\n\nOpen daily.\n\nTowels free.\n\n## Gym\n\nOpen at 6 am."
    assert section_chunks(text) == ["Welcome.", "Spa Open daily. Towels free.", "Gym Open at 6 am."]


def test_a_section_that_is_too_long_is_cut_into_fixed_size_pieces():
    assert section_chunks(f"## Long\n\n{TEN}", max_words=4) == ["Long w1 w2 w3", "w4 w5 w6 w7", "w8 w9 w10"]


def test_contains_answer_ignores_capitals_and_spaces_and_needs_every_word():
    assert contains_answer("A late check-out  until 1 pm\ncosts £20.", "late check-out until 1 pm costs £20")
    assert not contains_answer("A late check-out until 1 pm", "late check-out until 1 pm costs £20")


def test_measure_counts_answers_in_the_first_and_the_top_chunks_and_their_words():
    chunks = [("a", "the pool is open from 6 am"), ("b", "pool towels are free"), ("c", "gym closes at 9 pm")]
    questions = [("When does the pool open?", "open from 6 am"), ("Are pool towels free?", "towels are free")]
    found = measure(chunks, questions, k=1)
    assert found == {"hit_rate": 1.0, "first": 1.0, "words": 5.5}
    assert measure(chunks, [("Is the gym open late?", "towels are free")], k=1)["hit_rate"] == 0.0
    assert measure(chunks, []) == {"hit_rate": 0.0, "first": 0.0, "words": 0.0}


def test_choose_keeps_the_best_rate_within_the_budget_and_then_the_fewest_words():
    results = {
        "whole": {"hit_rate": 1.0, "words": 352},
        "small": {"hit_rate": 0.75, "words": 72},
        "overlap": {"hit_rate": 1.0, "words": 84},
        "sections": {"hit_rate": 1.0, "words": 135},
    }
    assert choose(results, budget=150) == "overlap"
    assert choose(results, budget=50) is None
    assert choose(results, budget=400) == "overlap"


def test_every_answer_stands_whole_in_one_document():
    for _, answer in CHUNK_QUESTIONS:
        assert sum(contains_answer(text, answer) for _, _, text in LONG_DOCUMENTS) == 1, answer


def test_the_four_strategies_on_the_hotel_documents():
    found = {name: measure(chunk_all(strategy), CHUNK_QUESTIONS) for name, strategy in STRATEGIES.items()}
    counts = {name: len(chunk_all(strategy)) for name, strategy in STRATEGIES.items()}
    assert counts == {
        "whole documents": 3,
        "fixed 30 words": 19,
        "fixed 30 words, overlap 10": 27,
        "sections": 10,
    }
    assert found["whole documents"] == {"hit_rate": 1.0, "first": 11 / 12, "words": 351.5}
    assert found["fixed 30 words"]["hit_rate"] == 9 / 12
    assert found["fixed 30 words"]["first"] == 7 / 12
    assert found["fixed 30 words, overlap 10"]["hit_rate"] == 1.0
    assert found["fixed 30 words, overlap 10"]["first"] == 8 / 12
    assert found["sections"]["hit_rate"] == found["sections"]["first"] == 1.0
    assert [round(found[name]["words"]) for name in STRATEGIES] == [352, 72, 84, 135]
    assert choose(found) == "fixed 30 words, overlap 10"


def test_with_only_the_first_chunk_sections_win():
    found = {name: measure(chunk_all(strategy), CHUNK_QUESTIONS, k=1) for name, strategy in STRATEGIES.items()}
    assert choose(found) == "sections"
    assert found["sections"]["first"] == 1.0
    assert found["sections"]["words"] == pytest.approx(57.25)
