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


PATTERNS = {
    "state": r"(While|Mientras) .+, ",
    "unwanted": r"(If .+, then|Si .+, entonces) ",
    "optional": r"(Where|Donde) .+, ",
}
EXPECTED = {"R5": "state", "R6": "state", "R7": "unwanted", "R8": "unwanted", "R9": "optional", "R10": "optional"}
OBLIGATION = re.compile(r"\b(shall|debe|deben)\b", re.IGNORECASE)
VAGUE = re.compile(
    r"\b(fast|quick|quickly|easy|easily|simple|nice|good|better|soon|often|many|few|some|several"
    r"|properly|correctly|appropriate|should|could|as possible|etc|rápido|rápida|rápidamente|fácil|fácilmente"
    r"|sencillo|sencilla|bonito|bonita|bueno|buena|bien|mejor|pronto|a menudo|muchos|muchas|pocos|pocas|algunos"
    r"|algunas|varios|varias|correctamente|adecuado|adecuada|debería|deberían|podría|posible)\b",
    re.IGNORECASE,
)
each = pytest.mark.parametrize("name", list(EXPECTED))


def requirement(name):
    text = str(load("REQUIREMENTS").get(name, "")).strip()
    assert text, f"{name} is empty"
    return text


def result(name):
    """Return what the system does: the part after 'shall'."""
    parts = OBLIGATION.split(requirement(name), maxsplit=1)
    return parts[-1].lower() if len(parts) > 1 else ""


@pytest.mark.it("Each requirement should begin like its pattern")
@each
def test_pattern(name):
    pattern = EXPECTED[name]
    assert re.match(PATTERNS[pattern], requirement(name)), f"{name} doesn't begin like the pattern '{pattern}'"


@pytest.mark.it("Each requirement should have 'shall' (or 'debe') exactly once")
@each
def test_one_obligation(name):
    assert len(OBLIGATION.findall(requirement(name))) == 1, f"{name} needs 'shall' once. Two are two requirements"


@pytest.mark.it("The requirements shouldn't have vague words")
@each
def test_vague(name):
    found = VAGUE.search(requirement(name))
    assert found is None, f"{name}: '{found.group()}' is vague. What would you measure?"


@pytest.mark.it("Each requirement should say what the system does, in at least three words")
@each
def test_result(name):
    assert len(result(name).split()) >= 3, f"{name}: what does the system do, exactly?"
    assert not re.search(r"\b(handle|manage|gestionar|manejar)\b", result(name)), (
        f"{name}: 'handle' can be anything. What does the person see?"
    )


@pytest.mark.it("R7 should be about a time that is taken, and R8 about a message that doesn't arrive")
def test_subject():
    assert re.search(r"time|appointment|slot|hora|cita|hueco", requirement("R7").lower()), (
        "R7 talks about something else"
    )
    assert re.search(r"message|reminder|confirmation|mensaje|recordatorio|confirmación", requirement("R8").lower()), (
        "R8 talks about something else"
    )
