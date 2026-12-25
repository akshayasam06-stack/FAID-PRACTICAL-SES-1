import csv
import json

# Function to calculate grade from percentage
def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

# Read student records from the CSV file
students = []

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = [
            int(row["python"]),
            int(row["maths"]),
            int(row["english"])
        ]

        total = sum(marks)
        percentage = total / 300 * 100

        student = {
            "roll_no": row["roll_no"],
            "name": row["name"],
            "marks": {
                "python": marks[0],
                "maths": marks[1],
                "english": marks[2]
            },
            "total": total,
            "percentage": round(percentage, 2),
            "grade": calculate_grade(percentage)
        }

        students.append(student)

# Read supplementary information from the sample JSON file
with open("supplementary.json", "r", encoding="utf-8") as file:
    supplementary_data = json.load(file)

# Combine student records and supplementary information
final_data = {
    "college_information": supplementary_data,
    "student_records": students
}

# Save the combined result into a new JSON file
with open("results.json", "w", encoding="utf-8") as file:
    json.dump(final_data, file, indent=4)

print("Student records processed successfully!")
print("Total students:", len(students))

for student in students:
    print(
        student["roll_no"],
        student["name"],
        "Total:", student["total"],
        "Percentage:", student["percentage"],
        "Grade:", student["grade"]
    )

print("Combined data saved in results.json")