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
    "always": r"(The|Each|No|El|La|Los|Las|Cada|Ningún|Ninguna) ",
    "event": r"(When|Cuando) .+, ",
}
EXPECTED = {"R1": "always", "R2": "always", "R3": "event", "R4": "event"}
OBLIGATION = re.compile(r"\b(shall|debe|deben)\b", re.IGNORECASE)
VAGUE = re.compile(
    r"\b(fast|quick|quickly|easy|easily|simple|nice|good|better|soon|often|many|few|some|several"
    r"|properly|correctly|appropriate|should|could|as possible|etc|rápido|rápida|rápidamente|fácil|fácilmente"
    r"|sencillo|sencilla|bonito|bonita|bueno|buena|bien|mejor|pronto|a menudo|muchos|muchas|pocos|pocas|algunos"
    r"|algunas|varios|varias|correctamente|adecuado|adecuada|debería|deberían|podría|posible)\b",
    re.IGNORECASE,
)
NUMBER = re.compile(
    r"\d|\b(one|two|three|four|five|six|ten|twelve|un|una|uno|dos|tres|cuatro|cinco|seis|diez|doce)\b", re.IGNORECASE
)
each = pytest.mark.parametrize("name", list(EXPECTED))


def requirement(name):
    text = str(load("REQUIREMENTS").get(name, "")).strip()
    assert text, f"{name} is empty"
    return text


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


@pytest.mark.it("R1 should say which data an appointment has")
def test_data():
    text = requirement("R1").lower()
    groups = [
        "animal|pet|mascota",
        "owner|person|dueñ|cliente",
        "time|date|hour|hora|fecha|día",
        "reason|motivo",
        "vet|veterinari",
        "phone|teléfono",
        "clinic|clínica",
    ]
    named = sum(bool(re.search(group, text)) for group in groups)
    assert named >= 3, "Name at least three pieces of data, so nobody has to guess them"


@pytest.mark.it("R2 should say who can see the data, or who can't")
def test_privacy():
    assert re.search(r"\b(only|not|never|nobody|no|solo|sólo|solamente|nunca|nadie)\b", requirement("R2").lower()), (
        "R2 doesn't say who can see it. Try with 'only to...'"
    )


@pytest.mark.it("R3 and R4 should have a number")
@pytest.mark.parametrize("name", ["R3", "R4"])
def test_number(name):
    after_article = re.sub(
        r"\b(una?|one) (persona?|person|owner|cita|appointment|dueñ\w+|cliente|mensaje|message|confirmación|recordatorio)\b",
        "",
        requirement(name),
        flags=re.IGNORECASE,
    )
    assert NUMBER.search(after_article), f"{name}: two people could understand different times. Write a number"
