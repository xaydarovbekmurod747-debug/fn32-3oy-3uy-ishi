students = {
    "Toxir": {"Python", "C++", "English"},
    "Sobir": {"Python", "Java"},
    "Bakir": {"C++", "English", "Python"},
    "Jalil": {"Java", "English"}
}


soni = {}
for ism, fanlar in students.items():
    soni[ism] = len(fanlar)
print(soni)


barcha = set()
for fanlar in students.values():
    barcha.update(fanlar)
print(barcha)

print(students["Toxir"].intersection(students["Bakir"]))


faqat_sobir = students["Sobir"].difference(
    students["Toxir"], students["Bakir"], students["Jalil"]
)
print(faqat_sobir)