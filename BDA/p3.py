# #Develop a MapReduce program to find the grades of students.

# Student data: (name, marks)
data = [
    ("Amit", 85),
    ("Neha", 72),
    ("Ravi", 60),
    ("Pooja", 45),
    ("Kiran", 30)
]

# Mapper
mapped = []
for name, marks in data:
    mapped.append((name, marks))

# Shuffle (group by student)
grouped = {}
for name, marks in mapped:
    if name not in grouped:
        grouped[name] = []
    grouped[name].append(marks)

# Reducer (assign grade)
result = {}
for name, marks_list in grouped.items():
    avg = sum(marks_list) / len(marks_list)

    if avg >= 75:
        grade = "A"
    elif avg >= 60:
        grade = "B"
    elif avg >= 50:
        grade = "C"
    elif avg >= 35:
        grade = "P"
    else:
        grade = "F"

    result[name] = grade

# Output
print("Student Grades:")
for name, grade in result.items():
    print(name, ":", grade)