IDEAS = {
    1: "Book an appointment",
    2: "Cancel an appointment",
    3: "Pay online",
    4: "Two people can't have the same time",
    5: "A message that confirms the appointment",
    6: "Choose the color of the page",
    7: "A reminder the day before",
    8: "See the medical history of the animal",
    9: "Give stars to the vet",
    10: "Change the time without cancelling",
}

# Each idea has a decision ("must", "could" or "won't") and a reason
SCOPE = {
    1: ("must", "It would be nice"),
    2: ("must", ""),
    3: ("must", ""),
    4: ("must", ""),
    5: ("must", ""),
    6: ("must", ""),
    7: ("must", ""),
    8: ("must", ""),
    9: ("must", ""),
    10: ("must", ""),
}

for decision in ("must", "could", "won't"):
    print(f"{decision}: {[choice for choice, _ in SCOPE.values()].count(decision)}")
