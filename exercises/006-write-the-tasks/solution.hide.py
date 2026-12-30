TASKS = [
    {
        "requirement": "R1",
        "do": "Write cancel(appointment), which frees its time",
        "check": "the test finds that time in the free ones",
    },
    {
        "requirement": "R1",
        "do": "Write the text of the message in messages.py",
        "check": "the test finds the animal and the time in the text",
    },
    {
        "requirement": "R1",
        "do": "Send the message from cancel",
        "check": "with a simulated message service, the test finds exactly one message",
    },
    {
        "requirement": "R1",
        "do": "Ignore the second time that the same appointment is cancelled",
        "check": "the test cancels twice and doesn't find a second message",
    },
]

for number, task in enumerate(TASKS, 1):
    print(f"{number}. {task['do']}")
    print(f"   Check: {task['check']}")
