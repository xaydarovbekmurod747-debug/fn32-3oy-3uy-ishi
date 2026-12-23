students = {
    "Toxir": {
        "age": 17,
        "grades": [5, 4, 5, 3],
        "hobbies": ["coding", "football", "reading"]
    },
    "Sobir": {
        "age": 18,
        "grades": [4, 5, 4, 5],
        "hobbies": ["football", "swimming"]
    },
    "Bakir": {
        "age": 17,
        "grades": [3, 4, 5, 4],
        "hobbies": ["coding", "swimming", "reading"]
    }
}

for ism, info in students.items():
    print(f"{ism}: {info['age']} yosh")

for ism, info in students.items():
    print(f"{ism}: {sum(info['grades'])}")

for ism, info in students.items():
    print(f"{ism}: {len(info['hobbies'])} ta")

barcha = set()
for info in students.values():
    barcha.update(info["hobbies"])
print(barcha)

umumiy = set(students["Toxir"]["hobbies"]).intersection(students["Bakir"]["hobbies"])