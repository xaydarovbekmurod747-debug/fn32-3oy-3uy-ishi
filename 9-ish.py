courses = {
    "Python": {"Toxir", "Sobir", "Bakir", "Jalil"},
    "Java": {"Sobir", "Jalil", "Anvar"},
    "Frontend": {"Toxir", "Bakir", "Anvar"}
}

python = courses["Python"]
java = courses["Java"]
frontend = courses["Frontend"]


print(python.intersection(java, frontend))


print(python.intersection(java))


print(python.difference(java, frontend))


print(java.intersection(frontend))


for kurs, oquvchilar in courses.items():
    print(f"{kurs}: {len(oquvchilar)} ta")