# Codomax Internship - Module 2
# Python Mini Project
# Student Grade Calculator


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


print("===== STUDENT GRADE CALCULATOR =====")

student_name = input("Enter student name: ")
num_subjects = int(input("Enter number of subjects: "))

subjects = []
marks = []

for i in range(num_subjects):
    print("\nSubject", i + 1)

    subject = input("Enter subject name: ")
    mark = float(input("Enter marks out of 100: "))

    subjects.append(subject)
    marks.append(mark)


total = sum(marks)
percentage = total / num_subjects
grade = calculate_grade(percentage)


# Check whether the student passed every subject
if all(mark >= 40 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"


print("\n========== RESULT ==========")

print("Student Name :", student_name)

print("\nSubject Marks")

for i in range(num_subjects):
    print(subjects[i], ":", marks[i])


print("\nTotal Marks :", total, "/", num_subjects * 100)
print("Percentage  :", round(percentage, 2), "%")
print("Grade       :", grade)
print("Result      :", result)

print("============================")
