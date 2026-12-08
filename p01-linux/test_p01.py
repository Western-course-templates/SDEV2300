"""Checks for Project 1. Answers are stored as SHA-256 hashes, so this file does not reveal them."""

import hashlib
import os
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).parent
EXPECTED = {
    "q1": "7902699be42c8a8e46fbbb4501726517e86b22c56a189f7625a6da49081b2451",
    "q2": "e998d857e5637aa94c02419c98be82013f1571b2f4be936b9c79eae57c17dd2f",
    "q3": "f57e5cb1f4532c008183057ecc94283801fcb5afe2d1c190e3dfd38c4da08042",
    "q4": "fec52565aa0cf18f57d7cf5b3ac728503b8992d2d6f7d46da1d1201090902b02",
    "q5": "b2c03f7e6a98dcfeb568cd82d3de69250681e3071c00accbcdd31709930401d3",
    "q6": "1ac978d867f51f867c0690857f50073f53b45a412f431af30f40039e14a2f8d1",
    "q7": "30883d1df2fc62f59d66255a70dc05f60d3d4ef4d3957e6e3e38e62f6e471bd0",
    "q8": "ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d",
    "q9": "5e59793240817681b48c758a50513239213b95366765fa56cd55893df9e6bac9",
    "q10": "e7f6c011776e8db7cd330b54174fd76f7d0216b612387a5ffcfb81e6f0919683",
}
NAME_ANSWERS = {"q5", "q6", "q7"}  # a path is fine for these; only the last part is checked


def load_answers():
    answers = {}
    for line in (HERE / "answers.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        answers[key.strip().lower()] = value.strip()
    return answers


def digest(key, value):
    value = value.strip().lower()
    if key in NAME_ANSWERS:
        value = os.path.basename(value.rstrip("/"))
    return hashlib.sha256(value.encode()).hexdigest()


@pytest.mark.parametrize("key", sorted(EXPECTED, key=lambda k: int(k[1:])))
def test_answer(key):
    answers = load_answers()
    assert key in answers, f"{key} is missing from answers.txt"
    assert answers[key] != "???", f"{key} has not been answered yet"
    assert digest(key, answers[key]) == EXPECTED[key], f"{key} is not correct yet"


def test_hello_script_is_executable():
    script = HERE / "hello.sh"
    assert script.exists(), "Create hello.sh in the p01-linux folder"
    assert os.access(script, os.X_OK), "hello.sh is not executable yet (use chmod +x)"


def test_hello_script_runs():
    script = HERE / "hello.sh"
    result = subprocess.run([str(script)], capture_output=True, text=True, timeout=10)
    assert result.returncode == 0
    assert "Hello" in result.stdout
    assert os.uname().nodename in result.stdout, "hello.sh should print the computer's host name"
