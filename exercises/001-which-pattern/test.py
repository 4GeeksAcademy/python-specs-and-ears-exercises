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


QUESTIONS = {
    1: ("always", "is there any moment in which it isn't true?"),
    2: ("event", "does it happen in one moment, or does it last?"),
    3: ("state", "does it happen in one moment, or does it last?"),
    4: ("unwanted", "does anybody want this to happen?"),
    5: ("optional", "is it true in all the clinics?"),
    6: ("event", "does it happen in one moment, or does it last?"),
    7: ("unwanted", "does anybody want this to happen?"),
    8: ("always", "is there any moment in which it isn't true?"),
    9: ("optional", "is it true in all the clinics?"),
    10: ("state", "does it happen in one moment, or does it last?"),
}


@pytest.mark.it("PATTERNS should have the right pattern for each sentence")
@pytest.mark.parametrize("number", list(QUESTIONS))
def test_patterns(number):
    answer = str(load("PATTERNS").get(number, "")).strip().lower()
    assert answer, f"Write the pattern of sentence {number}"
    pattern, question = QUESTIONS[number]
    assert answer == pattern, f"Sentence {number} isn't '{answer}'. Ask yourself: {question}"
