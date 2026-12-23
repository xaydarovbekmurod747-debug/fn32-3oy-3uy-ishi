students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading"],
    "Bakir": ["swimming", "writing"],
    "Jalil": ["coding", "football"]
}

barcha = set()
for mashgulotlar in students.values():
    barcha.update(mashgulotlar)

print(barcha)