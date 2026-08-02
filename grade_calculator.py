import csv
import sys
import os


# figure out what letter grade based on the average
def get_letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# read all the students from the csv file
def read_students(filename):
    students = []

    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if not row:
                continue

            # first column is the name rest are scores
            name = row[0]
            scores = list(map(float, row[1:]))

            # calculate all the stats for this student
            average = sum(scores) / len(scores)
            highest = max(scores)
            lowest = min(scores)
            letter = get_letter_grade(average)

            students.append({
                "name": name,
                "scores": scores,
                "average": average,
                "highest": highest,
                "lowest": lowest,
                "letter": letter
            })

    return students


# print the full grade report
def print_report(students):
    print("=" * 60)
    print("GRADE REPORT")
    print("=" * 60)

    # keep track of how many students got each grade
    grade_count = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

    class_total = 0
    highest_student = students[0]
    lowest_student = students[0]

    for student in students:
        class_total += student["average"]
        grade_count[student["letter"]] += 1

        # check if this is the best or worst student so far
        if student["average"] > highest_student["average"]:
            highest_student = student

        if student["average"] < lowest_student["average"]:
            lowest_student = student

        print(f"{student['name']:<15}"
              f"Average: {student['average']:.2f}   "
              f"Grade: {student['letter']}")

    # calculate the class average
    class_average = class_total / len(students)

    print("\n" + "=" * 60)
    print("CLASS STATISTICS")
    print("=" * 60)
    print(f"Class Average: {class_average:.2f}")
    print(f"Highest Student: {highest_student['name']} ({highest_student['average']:.2f})")
    print(f"Lowest Student: {lowest_student['name']} ({lowest_student['average']:.2f})")

    print("\nLetter Grades")
    for grade, count in grade_count.items():
        print(f"{grade}: {count}")


def main():
    # make sure the user gave a csv file
    if len(sys.argv) < 2:
        print("Usage:")
        print("python grade_calculator.py students.csv")
        return

    filename = sys.argv[1]

    # check if the file exists
    if not os.path.exists(filename):
        print("File not found.")
        return

    students = read_students(filename)

    if len(students) == 0:
        print("No student data found.")
        return

    print_report(students)


if __name__ == "__main__":
    main()