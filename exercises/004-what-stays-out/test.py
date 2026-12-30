import importlib.util
import re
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


def scope():
    decisions = load("SCOPE")
    assert set(decisions) == set(range(1, 11)), "SCOPE needs the 10 ideas"
    return {
        number: (choice.strip().lower().replace("’", "'"), reason.strip())
        for number, (choice, reason) in decisions.items()
    }


@pytest.mark.it("Each idea should have a decision: must, could or won't")
def test_decisions():
    for number, (choice, _) in scope().items():
        assert choice in ("must", "could", "won't"), f"Idea {number}: '{choice}' isn't one of the three decisions"


@pytest.mark.it("There should be 4 musts at most, and at least 3 won't")
def test_counts():
    choices = [choice for choice, _ in scope().values()]
    assert choices.count("must") <= 4, (
        f"There are {choices.count('must')} musts. If there were only one week, what would you remove?"
    )
    assert choices.count("won't") >= 3, "Leave at least 3 ideas out"


@pytest.mark.it("The decisions should follow the goal of the first version")
def test_goal():
    choices = {number: choice for number, (choice, _) in scope().items()}
    assert choices[1] == "must", "Most of the calls are to book. Read the goal again"
    for number in (6, 9):
        assert choices[number] != "must", f"Idea {number}: how many calls does it avoid?"


@pytest.mark.it("Each idea should have its own reason, with at least 4 words")
def test_reasons():
    reasons = [reason for _, reason in scope().values()]
    for number, (_, reason) in scope().items():
        assert len(reason.split()) >= 4, f"Idea {number}: explain the reason"
    assert len(set(reasons)) == len(reasons), "Two ideas have the same reason"


@pytest.mark.it("The reason of each must should talk about the calls")
def test_must_reasons():
    for number, (choice, reason) in scope().items():
        if choice == "must":
            assert re.search(r"call|phone|llam|teléfono", reason.lower()), (
                f"Idea {number}: how does it change the number of calls?"
            )
