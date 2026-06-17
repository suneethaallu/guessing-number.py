# Student Performance Evaluation

name = input("Enter student name: ")

marks = float(input("Enter marks (0-100): "))

if marks >= 90:
    grade = "A+"
    performance = "Excellent"
elif marks >= 80:
    grade = "A"
    performance = "Very Good"
elif marks >= 70:
    grade = "B"
    performance = "Good"
elif marks >= 60:
    grade = "C"
    performance = "Average"
elif marks >= 50:
    grade = "D"
    performance = "Needs Improvement"
else:
    grade = "F"
    performance = "Fail"

print("\n--- Student Report ---")
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)
print("Performance:", performance)