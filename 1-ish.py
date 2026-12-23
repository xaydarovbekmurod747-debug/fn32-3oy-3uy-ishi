students = {
    "Toxir": ["coding", "reading", "swimming"],
    "Sobir": ["boxing", "reading"],
    "Bakir": ["swimming", "writing"],
    "Jalil": ["coding", "football", "reading"]
}

natija = {}
for ism, mashgulotlar in students.items():
    natija[ism] = len(mashgulotlar)

print(natija)