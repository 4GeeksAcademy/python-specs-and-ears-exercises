SITUATIONS = {
    1: "Lince wants to book appointments for two animals at the same time. Nobody has written yet how it works.",
    2: "The module of the calendar works and has 40 tests, but nobody understands it. "
    "You want to write it again without changing what it does.",
    3: "A model classifies the messages by urgency. It gets 7 of 10 right, and you want 9.",
    4: "On the last day of the month, the reminders aren't sent. You have a test that shows it.",
    5: "Two teams will build at the same time the page and the program that saves the data.",
    6: "30% of the people begin to book and don't finish. Nobody knows why.",
}

# Each situation has a method ("SDD", "GDD" or "ODD") and a reason
METHODS = {
    1: ("SDD", "First you have to decide the behavior: one time or two, and what happens if only one is free"),
    2: ("GDD", "The 40 tests already say what is right. You change the code and keep them green"),
    3: ("ODD", "There is a number and a target, but nobody knows which change will improve it"),
    # SDD is also right if nobody has decided what should happen on that day
    4: ("GDD", "The test that fails is the goal. It's finished when it passes and the others still pass"),
    5: ("SDD", "The two teams need the same description before they begin, or the parts won't fit"),
    6: ("ODD", "You know the number that you want to improve, but not the cause"),
}

for number, (method, reason) in METHODS.items():
    print(f"{number}: {method}")
