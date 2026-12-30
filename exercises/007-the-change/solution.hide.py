SPEC = {
    "R1": "The system shall save the animal, the owner, the reason and the time of each appointment.",
    "R2": "When a person books an appointment, the system shall send a confirmation in 1 minute or less.",
    "R3": "When there are 48 hours left until an appointment, the system shall send a reminder to the owner.",
    "R4": "When a person cancels an appointment with 24 hours or more left, the system shall free its time.",
    "R5": "If the time is already taken, then the system shall reject the appointment and show the next 3 free times.",
    "R6": (
        "While there are less than 24 hours left until an appointment, "
        "the system shall show the phone of the clinic instead of the button Cancel."
    ),
}

TASKS = {
    "T1": {
        "requirements": ["R1"],
        "done": True,
        "do": "Write the model Appointment",
        "check": "the test with a missing field fails with a clear message",
    },
    "T2": {
        "requirements": ["R2"],
        "done": True,
        "do": "Send the confirmation",
        "check": "the test finds one message after a booking",
    },
    "T3": {
        "requirements": ["R3"],
        "done": False,
        "do": "Change needs_reminder(appointment, now) to 48 hours",
        "check": "the tests with 49, 48 and 47 hours pass",
    },
    "T4": {
        "requirements": ["R3"],
        "done": True,
        "do": "Run the reminders each hour",
        "check": "two runs in a row send only one message",
    },
    "T5": {
        "requirements": ["R4", "R6"],
        "done": False,
        "do": "Change cancel(appointment, now), so it rejects less than 24 hours",
        "check": "the tests with 25, 24 and 23 hours pass",
    },
    "T6": {
        "requirements": ["R4", "R6"],
        "done": False,
        "do": "Show the button Cancel, or the phone if there are less than 24 hours left",
        "check": "open the page with one appointment of each type",
    },
    "T7": {
        "requirements": ["R5"],
        "done": True,
        "do": "Reject a time that is taken, and show 3 free ones",
        "check": "the test books the same time twice",
    },
    "T8": {
        "requirements": ["R3"],
        "done": False,
        "do": "On the day of the change, send the reminders of the appointments with between 24 and 48 hours left",
        "check": "the test finds one reminder for each appointment, not zero and not two",
    },
}

print(f"Requirements: {len(SPEC)}")
print(f"Tasks to do: {', '.join(name for name, task in TASKS.items() if not task['done'])}")
print(f"Tasks that stay: {', '.join(name for name, task in TASKS.items() if task['done'])}")
