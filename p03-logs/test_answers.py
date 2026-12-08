"""Checks for Part 1. Answers are stored as SHA-256 hashes, so this file does not reveal them."""

import hashlib
from pathlib import Path

import pytest

HERE = Path(__file__).parent
EXPECTED = {
    "q1": "ee0d6c299a70d20946c1bbdba7e14d32bd0214291344fad4a050f42e0197f866",
    "q2": "1a6562590ef19d1045d06c4055742d38288e9e6dcd71ccde5cee80f1d5a774eb",
    "q3": "3b5cd36857cbc87d59a841d2d375222d234ccf0317fb8656eceb0856c0c68048",
    "q4": "90930da02aaf5117563a97646237a99c145f397b8cf7c2b4ff15722ae9da5656",
    "q5": "8527a891e224136950ff32ca212b45bc93f69fbb801c3b1ebedac52775f99e61",
    "q6": "1a6562590ef19d1045d06c4055742d38288e9e6dcd71ccde5cee80f1d5a774eb",
    "q7": "c9f12cbac88605d425a8c342931e771ee351f5232f2c5bd5e233ebdaf222daba",
}


def load_answers():
    answers = {}
    for line in (HERE / "answers.txt").read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            answers[key.strip().lower()] = value.strip()
    return answers


@pytest.mark.parametrize("key", sorted(EXPECTED))
def test_answer(key):
    answers = load_answers()
    assert answers.get(key, "???") != "???", f"{key} has not been answered yet"
    value = answers[key].strip().lower()
    assert hashlib.sha256(value.encode()).hexdigest() == EXPECTED[key], f"{key} is not correct yet"
