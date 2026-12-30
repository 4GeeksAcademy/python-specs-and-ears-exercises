SENTENCES = {
    1: "Each animal has one file, and only one.",
    2: "When an owner changes their phone number, the reception wants to know.",
    3: "During the whole time that an animal is in hospital, its owner wants to see how it is.",
    4: "Sometimes the bank rejects the card.",
    5: "Two of our clinics have a car park. Tell people where it is.",
    6: "The moment a vet finishes a visit, the owner wants the instructions.",
    7: "Sometimes the photo that people send us can't be opened.",
    8: "Nobody from outside the clinic can see an invoice.",
    9: "The clinic of the port is the only one with an X-ray machine.",
    10: "We don't want to receive online bookings for as long as the building work lasts.",
}

# Write "always", "event", "state", "unwanted" or "optional"
PATTERNS = {
    1: "always",
    2: "event",
    3: "state",
    4: "unwanted",
    5: "optional",
    6: "event",
    7: "unwanted",
    8: "always",
    9: "optional",
    10: "state",
}

for pattern in ("always", "event", "state", "unwanted", "optional"):
    print(f"{pattern}: {list(PATTERNS.values()).count(pattern)}")
