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
    1: ("must", "It's the reason of most of the 50 calls"),
    2: ("must", "Without it, people have to call, and the time isn't free for another animal"),
    3: ("won't", "It doesn't avoid any call to book or to cancel, and it needs contracts"),
    4: ("must", "If it happens, the reception has to call both people"),
    5: ("must", "Without it, people call to ask if the appointment is really booked"),
    6: ("won't", "It doesn't change the number of calls"),
    7: ("could", "It avoids forgotten appointments, but not calls to book"),
    8: ("won't", "It's private data, and it needs its own rules"),
    9: ("won't", "It doesn't help the reception with the 80 calls"),
    10: ("could", "Cancelling and booking again already does it in two steps"),
}

for decision in ("must", "could", "won't"):
    print(f"{decision}: {[choice for choice, _ in SCOPE.values()].count(decision)}")
