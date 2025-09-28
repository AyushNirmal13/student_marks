

import numpy as np

# Initialize the marks array
marks=np.array([[88,92,85,78],
               [76,85,90,89],
               [92,88,95,94],
               [65,70,72,68],
               [90,95,91,99]])

# Compute totals and averages per student
total_marks = np.sum(marks, axis=1)
total_avg = np.mean(marks, axis=1)

# Print totals and averages using a loop for prettier, aligned output
print("Student-wise totals and averages:")
for i, (t, a) in enumerate(zip(total_marks, total_avg), start=1):
    print(f"  Student {i:2d}: Total = {t:3d}, Average = {a:5.2f}")

# Identify topper and lowest scorer and print neatly
topper_index = np.argmax(total_marks)
lowerst_index = np.argmin(total_marks)

print()
print(f"Topper : Student {topper_index+1} | Total = {total_marks[topper_index]} | Average = {total_avg[topper_index]:.2f}")
print(f"Lowest : Student {lowerst_index+1} | Total = {total_marks[lowerst_index]} | Average = {total_avg[lowerst_index]:.2f}")

# Find students scoring above 90 in any subject and print as comma-separated list
above_90 = np.any(marks > 90, axis=1)
students_above_90 = np.where(above_90)[0] + 1

print()
if students_above_90.size:
    print("Students scoring above 90 in any subject:", ", ".join(map(str, students_above_90)))
else:
    print("No student scored above 90 in any subject.")

# Compute and print average marks per subject in a tidy list
avg_subjects = np.mean(marks, axis=0)
print()
print("Average marks per subject:")
for j, avg in enumerate(avg_subjects, start=1):
    print(f"  Subject {j}: {avg:5.2f}")
