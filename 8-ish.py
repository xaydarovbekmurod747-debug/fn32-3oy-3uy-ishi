students = {
    "Toxir": {"phone": "991234567", "city": "Fergana"},
    "Sobir": {"phone": "901234567", "city": "Tashkent"},
    "Bakir": {"phone": "991234567", "city": "Fergana"},
    "Jalil": {"phone": "931234567", "city": "Andijan"}
}


for ism, info in students.items():
    print(f"{ism}: {info['phone']}, {info['city']}")


shaharlar = set()
for info in students.values():
    shaharlar.add(info["city"])
print(shaharlar)

raqamlar = set()
for info in students.values():
    raqamlar.add(info["phone"])
print(raqamlar)