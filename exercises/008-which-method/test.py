import importlib.util
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).parent


def load(name):
    """Load one name from the student's app.py."""
    spec = importlib.util.spec_from_file_location("student_app", HERE / "app.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    try:
        spec.loader.exec_module(module)
    except Exception as error:
        pytest.fail(f"app.py stops with {type(error).__name__}: {error}")
    assert hasattr(module, name), f"app.py needs something called {name}"
    return getattr(module, name)


ANSWERS = {1: ["SDD"], 2: ["GDD"], 3: ["ODD"], 4: ["GDD", "SDD"], 5: ["SDD"], 6: ["ODD"]}
QUESTIONS = {
    1: "Does anybody know yet how it has to behave?",
    2: "What tells you that the new code does the same as the old one?",
    3: "What are you trying to change, and do you know how?",
    4: "What tells you that the bug is fixed?",
    5: "What do the two teams need to share before they begin?",
    6: "What do you know, and what don't you know?",
}


@pytest.mark.it("METHODS should have a method that fits each situation")
@pytest.mark.parametrize("number", list(ANSWERS))
def test_methods(number):
    method = load("METHODS")[number][0].strip().upper()
    assert method in ("SDD", "GDD", "ODD"), f"Situation {number}: write SDD, GDD or ODD"
    assert method in ANSWERS[number], f"Situation {number}: {QUESTIONS[number]}"


@pytest.mark.it("Each situation should have its own reason, with at least 5 words")
def test_reasons():
    reasons = [reason.strip() for _, reason in load("METHODS").values()]
    for number, reason in enumerate(reasons, 1):
        assert len(reason.split()) >= 5, f"Situation {number}: explain the reason"
    assert len(set(reasons)) == len(reasons), "Two situations have the same reason"
