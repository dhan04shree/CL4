import sys

for line in sys.stdin:
    name, marks = line.strip().split(",")
    marks = int(marks)

    if marks >= 90:
        grade = "A+"
    elif marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "Fail"

    print(f"{name}\t{grade}")