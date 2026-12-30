TASKS = [
    {
        "requirement": "",
        "do": "Do the cancellations",
        "check": "It works",
    },
]

for number, task in enumerate(TASKS, 1):
    print(f"{number}. {task['do']}")
    print(f"   Check: {task['check']}")
