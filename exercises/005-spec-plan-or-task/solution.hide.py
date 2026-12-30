SENTENCES = {
    1: "The appointments are saved in a JSON file.",
    2: "An appointment lasts 20 minutes, and 40 if it's the first one.",
    3: "Write the function free_times(day) and its test.",
    4: "When a person cancels, the system shall free that time.",
    5: "Change the text of the button from 'Send' to 'Book'.",
    6: "The rules of the calendar don't know anything about the messages.",
    7: "Add the field reason to the model Appointment.",
    8: "The system shall not show the phone of an owner to other owners.",
    9: "Prepare 5 example appointments for the tests.",
    10: "Pydantic validates the data of the form.",
    11: "If a message isn't delivered, then the system shall show it in the list of calls.",
    12: "The messages are sent from one single module, messages.py.",
}

# Write "spec", "plan" or "task"
TYPES = {
    1: "plan",
    2: "spec",  # It has no "shall", but a person at the clinic sees it
    3: "task",
    4: "spec",
    5: "task",
    6: "plan",  # Nobody outside the program can notice it
    7: "task",
    8: "spec",
    9: "task",
    10: "plan",
    11: "spec",
    12: "plan",
}

for name in ("spec", "plan", "task"):
    print(f"{name}: {', '.join(str(n) for n, answer in TYPES.items() if answer == name)}")
