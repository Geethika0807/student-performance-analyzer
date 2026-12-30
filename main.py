
import numpy as np

# ==========================================
# STUDENT PERFORMANCE & ACADEMIC INSIGHTS ANALYZER
# ==========================================

print("\n==============================================")
print("   STUDENT PERFORMANCE & ACADEMIC ANALYZER")
print("==============================================")

# STEP 1: Student Names

students = np.array([
    "Geethika",
    "Akshay",
    "Mohith",
    "Gopi",
    "Latha"
])

# STEP 2: Subject Names

subjects = np.array([
    "Maths",
    "Python",
    "DBMS",
    "English"
])

# STEP 3: Student Marks (2D NumPy Array)

marks = np.array([
    [90, 95, 88, 92],
    [85, 80, 90, 86],
    [78, 82, 75, 80],
    [95, 92, 96, 94],
    [65, 70, 68, 72]
])

# STEP 4: Display Student Dataset

print("\nSTUDENT DATASET")
print("----------------------------------------------")

for i in range(len(students)):
    print(students[i], ":", marks[i])

# STEP 5: Calculate Total Marks

student_totals = np.sum(marks, axis=1)

print("\nSTUDENT TOTAL MARKS")
print("----------------------------------------------")

for i in range(len(students)):
    print(students[i], ":", student_totals[i], "/ 400")

# STEP 6: Calculate Student Averages

student_averages = np.mean(marks, axis=1)

print("\nSTUDENT AVERAGES")
print("----------------------------------------------")

for i in range(len(students)):
    print(students[i], ":", round(student_averages[i], 2))

# STEP 7: Calculate Subject-wise Averages

subject_averages = np.mean(marks, axis=0)

print("\nSUBJECT-WISE AVERAGES")
print("----------------------------------------------")

for i in range(len(subjects)):
    print(subjects[i], ":", round(subject_averages[i], 2))

# STEP 8: Find Highest and Lowest Marks

highest_marks = np.max(marks)
lowest_marks = np.min(marks)

print("\nCLASS MARKS STATISTICS")
print("----------------------------------------------")

print("Highest Mark:", highest_marks)
print("Lowest Mark:", lowest_marks)

# STEP 9: Identify Class Topper

topper_index = np.argmax(student_averages)

topper_name = students[topper_index]
topper_average = student_averages[topper_index]

print("\nCLASS TOPPER")
print("----------------------------------------------")

print("Name:", topper_name)
print("Average:", round(topper_average, 2))

# STEP 10: Identify Best Performing Subject

best_subject_index = np.argmax(subject_averages)

best_subject = subjects[best_subject_index]

print("\nBEST PERFORMING SUBJECT")
print("----------------------------------------------")

print("Subject:", best_subject)
print("Average:", round(subject_averages[best_subject_index], 2))

# STEP 11: Identify Weakest Performing Subject

weakest_subject_index = np.argmin(subject_averages)

weakest_subject = subjects[weakest_subject_index]

print("\nNEEDS MOST IMPROVEMENT")
print("----------------------------------------------")

print("Subject:", weakest_subject)
print("Average:", round(subject_averages[weakest_subject_index], 2))

# STEP 12: Identify Passed and Failed Students

passing_marks = 40

passed_students = student_averages >= passing_marks
failed_students = student_averages < passing_marks

print("\nSTUDENT PASS / FAIL REPORT")
print("----------------------------------------------")

for i in range(len(students)):

    if passed_students[i]:
        print(students[i], ": PASS")
    else:
        print(students[i], ": FAIL")

# STEP 13: Calculate Pass Percentage

total_students = len(students)

pass_count = np.sum(passed_students)
fail_count = np.sum(failed_students)

pass_percentage = (pass_count / total_students) * 100

print("\nCLASS RESULT")
print("----------------------------------------------")

print("Total Students:", total_students)
print("Passed Students:", pass_count)
print("Failed Students:", fail_count)
print("Pass Percentage:", round(pass_percentage, 2), "%")

# STEP 14: Identify Students Scoring Above 90 Average

high_performers = student_averages >= 90

print("\nHIGH PERFORMING STUDENTS")
print("----------------------------------------------")

if np.any(high_performers):

    for i in range(len(students)):
        if high_performers[i]:
            print(students[i], "-", round(student_averages[i], 2))

else:
    print("No high performing students found.")

# STEP 15: Subject-wise Highest and Lowest Marks

print("\nSUBJECT-WISE MARK ANALYSIS")
print("----------------------------------------------")

for i in range(len(subjects)):

    print(subjects[i])
    print("Highest:", np.max(marks[:, i]))
    print("Lowest:", np.min(marks[:, i]))

# STEP 16: Overall Class Average

overall_average = np.mean(marks)

print("\nOVERALL CLASS PERFORMANCE")
print("----------------------------------------------")

print("Class Average:", round(overall_average, 2))

# FINAL MESSAGE

print("\n==============================================")
print("       ANALYSIS COMPLETED SUCCESSFULLY!")
print("==============================================")
