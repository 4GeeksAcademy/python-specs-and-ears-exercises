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


OBLIGATION = re.compile(r"\b(shall|debe|deben)\b", re.IGNORECASE)
VAGUE = re.compile(
    r"\b(fast|quick|quickly|easy|easily|simple|nice|good|better|soon|often|many|few|some|several"
    r"|properly|correctly|appropriate|should|could|as possible|etc|rápido|rápida|rápidamente|fácil|fácilmente"
    r"|sencillo|sencilla|bonito|bonita|bueno|buena|bien|mejor|pronto|a menudo|muchos|muchas|pocos|pocas|algunos"
    r"|algunas|varios|varias|correctamente|adecuado|adecuada|debería|deberían|podría|posible)\b",
    re.IGNORECASE,
)


def tasks():
    found = load("TASKS")
    for number, task in enumerate(found, 1):
        for key in ("requirement", "do", "check"):
            assert str(task.get(key, "")).strip(), f"Task {number}: '{key}' is missing or empty"
    return found


@pytest.mark.it("There should be between 3 and 5 tasks, with their three keys")
def test_count():
    assert 3 <= len(tasks()) <= 5, f"There are {len(tasks())} tasks"


@pytest.mark.it("Each task should cite the requirement R1")
def test_requirement():
    for number, task in enumerate(tasks(), 1):
        assert task["requirement"] == "R1", f"Task {number} cites '{task['requirement']}', and it doesn't exist here"


@pytest.mark.it("The tasks should cover the two things that R1 does")
def test_cover():
    done = " ".join(task["do"] for task in tasks()).lower()
    assert re.search(r"free|liber|libre|available|disponible", done), "No task frees the time"
    assert re.search(r"message|mensaje", done), "No task sends the message"


@pytest.mark.it("Each check should say what somebody does and what they find")
def test_checks():
    checks = [task["check"].strip().lower() for task in tasks()]
    for number, check in enumerate(checks, 1):
        assert len(check.split()) >= 5, f"Task {number}: what do you run, and what do you find?"
        assert not re.search(r"\b(it works|works well|is right|funciona|está bien)\b", check), (
            f"Task {number}: how do you know it?"
        )
        found = VAGUE.search(check)
        assert found is None, f"Task {number}: '{found.group()}' is vague"
    assert len(set(checks)) == len(checks), "Two tasks have the same check"
