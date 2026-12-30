REQUIREMENTS = {
    "R5": "",
    "R6": "",
    "R7": "If there is an error, then the system shall handle it correctly.",
    "R8": "",
    "R9": "",
    "R10": "",
}

for name, text in REQUIREMENTS.items():
    print(f"{name}: {text.split()[0] if text else 'empty'}")
