REQUIREMENTS = {
    "R5": (
        "While the clinic is closed, the system shall answer the first message of each person "
        "with the opening hours and the emergency phone."
    ),
    "R6": "While a vet is on holiday, the system shall not offer any time with that vet.",
    "R7": "If the time is already taken, then the system shall reject the appointment and show the next 3 free times.",
    "R8": (
        "If a message isn't delivered after 3 attempts, "
        "then the system shall add the owner to the list of calls of the reception."
    ),
    "R9": "Where the clinic treats exotic animals, the system shall ask for the species before it shows the times.",
    "R10": "Where the clinic has online payment, the system shall add a payment link to the confirmation.",
}

for name, text in REQUIREMENTS.items():
    print(f"{name}: {text.split()[0] if text else 'empty'}")
