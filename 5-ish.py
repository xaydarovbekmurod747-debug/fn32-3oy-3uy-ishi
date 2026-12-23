students = {
    "Toxir": ["991234567", "951112233"],
    "Sobir": ["991234567", "901234567"],
    "Bakir": ["951112233", "931112233"]
}

raqamlar = set()
for telefonlar in students.values():
    raqamlar.update(telefonlar)

print(raqamlar)