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


ANSWERS = {
    1: "plan",
    2: "spec",
    3: "task",
    4: "spec",
    5: "task",
    6: "plan",
    7: "task",
    8: "spec",
    9: "task",
    10: "plan",
    11: "spec",
    12: "plan",
}
QUESTIONS = {
    "spec": "could somebody at the clinic notice it without opening the code?",
    "plan": "is it a decision about how to build it?",
    "task": "is it a piece of work that you can finish and cross out?",
}


@pytest.mark.it("TYPES should have the right type for each sentence")
@pytest.mark.parametrize("number", list(ANSWERS))
def test_types(number):
    answer = str(load("TYPES").get(number, "")).strip().lower()
    assert answer in QUESTIONS, f"Sentence {number}: write spec, plan or task"
    assert answer == ANSWERS[number], f"Sentence {number} isn't a {answer}. Ask yourself: {QUESTIONS[answer]}"
