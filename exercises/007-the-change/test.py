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


SAME = {
    "R1": "The system shall save the animal, the owner, the reason and the time of each appointment.",
    "R2": "When a person books an appointment, the system shall send a confirmation in 1 minute or less.",
    "R5": "If the time is already taken, then the system shall reject the appointment and show the next 3 free times.",
}
OLD_R4 = "When a person cancels an appointment on the page, the system shall free its time."


@pytest.mark.it("R3 should say 48 hours, and not 24")
def test_reminder():
    text = load("SPEC").get("R3", "")
    assert "48" in text and "24" not in text, "R3 describes the reminder of yesterday, not the one of today"


@pytest.mark.it("R4 should say until when a person can cancel")
def test_cancel():
    text = load("SPEC").get("R4", "")
    assert text != OLD_R4, "R4 says that a person can always cancel. Is it still true?"
    assert "24" in text, "R4 needs its limit in hours"


@pytest.mark.it("R6 should say what happens with less than 24 hours left")
def test_new_requirement():
    text = load("SPEC").get("R6", "")
    assert text, "R6 is missing"
    assert "24" in text, "R6 needs its limit in hours"
    assert re.search(r"\b(shall|debe)\b", text), "R6 needs 'shall'"
    assert re.search(r"phone|call|teléfono|llam", text.lower()), "How does the person cancel now? R6 doesn't say it"


@pytest.mark.it("The other requirements should stay the same")
def test_same():
    for name, text in SAME.items():
        assert load("SPEC").get(name) == text, f"{name} wasn't part of the change"


@pytest.mark.it("The affected tasks should be open again, with their new text")
def test_redo():
    tasks = load("TASKS")
    for name in ("T3", "T5", "T6"):
        assert name in tasks and tasks[name]["done"] is False, f"Is what {name} did still right after the change?"
    assert "48" in tasks["T3"]["do"] + tasks["T3"]["check"], "T3 still describes the old reminder"
    assert "24" in tasks["T5"]["do"] + tasks["T5"]["check"], "T5 doesn't say anything about the new limit"


@pytest.mark.it("The tasks that aren't affected should stay done")
def test_stay():
    tasks = load("TASKS")
    for name in ("T1", "T2", "T4", "T7"):
        assert name in tasks and tasks[name]["done"] is True, (
            f"Why does {name} have to be done again? The change doesn't touch it"
        )


@pytest.mark.it("Each requirement should have a task, and each task a requirement that exists")
def test_cover():
    spec, tasks = load("SPEC"), load("TASKS")
    cited = {requirement for task in tasks.values() for requirement in task["requirements"]}
    assert cited <= set(spec), f"These requirements don't exist: {sorted(cited - set(spec))}"
    assert set(spec) <= cited, f"No task covers {sorted(set(spec) - cited)}"
    for name in set(tasks) - {f"T{number}" for number in range(1, 8)}:
        assert tasks[name]["done"] is False, f"{name} is new. It can't be done yet"
        assert tasks[name]["do"].strip() and tasks[name]["check"].strip(), f"{name} needs its 'do' and its 'check'"
