REQUIREMENTS = {
    "R1": "",
    "R2": "",
    "R3": "The confirmation should arrive fast.",
    "R4": "",
}

for name, text in REQUIREMENTS.items():
    print(f"{name}: {len(text.split())} words")
