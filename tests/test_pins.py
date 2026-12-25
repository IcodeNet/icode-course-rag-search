"""The pinned model is named in two places, for Python and for the npm scripts; they must agree."""

import json
from pathlib import Path

from course_support.live import PINNED_EMBEDDING_MODEL

PACKAGE = Path(__file__).resolve().parents[1] / "course" / "package.json"


def test_package_json_pins_the_same_embedding_model():
    assert json.loads(PACKAGE.read_text(encoding="utf-8"))["config"]["embeddingModel"] == PINNED_EMBEDDING_MODEL
