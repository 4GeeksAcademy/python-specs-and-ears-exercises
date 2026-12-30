REQUIREMENTS = {
    "R1": "The system shall save the animal, the owner, the reason and the time of each appointment.",
    "R2": "The system shall show the phone and the address of an owner only to the staff of the clinic.",
    "R3": "When a person books an appointment, the system shall send a confirmation in 1 minute or less.",
    "R4": "When there are 24 hours left until an appointment, the system shall send a reminder to the owner.",
}

for name, text in REQUIREMENTS.items():
    print(f"{name}: {len(text.split())} words")
