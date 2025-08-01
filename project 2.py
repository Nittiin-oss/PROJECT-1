
#Python

# Problem Statement 1: Student Marks and Grades Summary

# --- Input (as per the image description) ---
# Input: Student Names, Marks in 3 Subjects

# Let's create some sample input data.
# In a real scenario, you might read this from a CSV file, a database, or user input.
# For simplicity, we'll use a dictionary where keys are student names
# and values are lists of their marks in 3 subjects.

student_data = {
    "Alice": [85, 90, 78],
    "Bob": [72, 65, 80],
    "Charlie": [92, 88, 95],
    "Diana": [60, 70, 68],
    "Eve": [88, 82, 90]
}

# --- Python Code to achieve Expected Output ---

print("--- Student Marks and Grades Summary ---")
print("-" * 40)

# Initialize variables for overall calculations
total_students = len(student_data)
total_sum_all_students = 0
total_marks_per_subject = [0, 0, 0] # For 3 subjects

student_results = {} # To store individual student results for easy lookup later

# 1. Iterate through each student to calculate individual totals and averages
for student_name, marks in student_data.items():
    total_marks = sum(marks)
    average_marks = total_marks / len(marks)
    grade = ""

    # Assign Grade (you can adjust grading criteria as needed)
    if average_marks >= 90:
        grade = "A"
    elif average_marks >= 80:
        grade = "B"
    elif average_marks >= 70:
        grade = "C"
    elif average_marks >= 60:
        grade = "D"
    else:
        grade = "F"

    student_results[student_name] = {
        "Total": total_marks,
        "Average": average_marks,
        "Grade": grade
    }

    total_sum_all_students += total_marks
    for i in range(len(marks)):
        total_marks_per_subject[i] += marks[i]

    # Print individual student details (Part of "Total and average for each student" and "Grade")
    print(f"Student: {student_name}")
    print(f"  Marks: {marks}")
    print(f"  Total Marks: {total_marks}")
    print(f"  Average Marks: {average_marks:.2f}") # Formatted to 2 decimal places
    print(f"  Grade: {grade}")
    print("-" * 20)

# --- Expected Output (as per the image description) ---
# - Total and average for each student
# - Grade
# - Class average and topper

print("\n--- Class Summary ---")
print("-" * 40)

# 2. Calculate Class Average
class_total_marks = total_sum_all_students
class_average = class_total_marks / (total_students * len(student_data[next(iter(student_data))])) # total marks possible

# Calculate average for each subject (optional, but good for analysis)
class_avg_per_subject = [total / total_students for total in total_marks_per_subject]


print(f"Total Number of Students: {total_students}")
print(f"Total Marks for all Students: {class_total_marks}")
print(f"Class Average Percentage (based on total possible marks): {class_average:.2f}")
print(f"Average Marks Per Subject: {class_avg_per_subject}")


# 3. Find Class Topper
class_topper_name = None
highest_average = -1

for student_name, data in student_results.items():
    if data["Average"] > highest_average:
        highest_average = data["Average"]
        class_topper_name = student_name

print(f"\nClass Topper: {class_topper_name} (with an average of {highest_average:.2f})")
print("-" * 40)
