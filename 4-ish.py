students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading", "coding"],
    "Bakir": ["swimming", "writing", "coding"],
    "Jalil": ["coding", "football", "reading"]
}

toxir_sobir = set(students["Toxir"]).intersection(students["Sobir"])
toxir_bakir = set(students["Toxir"]).intersection(students["Bakir"])
sobir_jalil = set(students["Sobir"]).intersection(students["Jalil"])

print("Toxir va Sobir:", toxir_sobir)
print("Toxir va Bakir:", toxir_bakir)
print("Sobir va Jalil:", sobir_jalil)