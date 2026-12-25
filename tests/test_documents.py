"""Tests for the invented documents and the golden set that every lesson searches and measures."""

import re

from course_support.documents import DOCUMENTS, GOLDEN_SET, Document


def test_every_document_has_a_unique_id_a_title_and_text():
    ids = [document.id for document in DOCUMENTS]
    assert len(ids) == len(set(ids))
    for document in DOCUMENTS:
        assert re.fullmatch(r"D\d{2}", document.id)
        assert document.title.strip() and document.text.strip()


def test_the_searchable_text_is_the_title_and_the_body():
    assert Document("D99", "Spa", "Open daily.").searchable == "Spa. Open daily."


def test_every_golden_question_names_documents_that_exist():
    ids = {document.id for document in DOCUMENTS}
    for question, relevant in GOLDEN_SET:
        assert question.strip()
        assert relevant, f"{question!r} has no right document"
        assert relevant <= ids, f"{question!r} names a document that does not exist"


def test_the_golden_questions_are_all_different():
    questions = [question for question, _ in GOLDEN_SET]
    assert len(questions) == len(set(questions))


def test_every_email_address_is_at_example_com():
    for document in DOCUMENTS:
        for address in re.findall(r"[\w.+-]+@[\w.-]+", document.text):
            assert address.endswith("@example.com"), address
