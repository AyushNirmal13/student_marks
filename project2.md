# Project 2 — Student Marks (Q&A)

Q: What is this project?
A: A small NumPy-based script that computes per-student totals and averages,
   identifies the topper and lowest scorer, finds students who scored above 90
   in any subject, and computes subject-wise averages.

Q: Where is the code?
A: prj2.py in the same folder.

Q: How does the code work (brief)?
A:
- marks: a 2D NumPy array (rows = students, columns = subjects).
- total_marks: sum across subjects for each student (axis=1).
- total_avg: mean across subjects for each student (axis=1).
- topper/lowest: indices from argmax/argmin on total_marks.
- above_90: boolean per student if any subject > 90 (np.any).
- avg_subjects: mean across students for each subject (axis=0).

Q: How to run?
A: Install numpy (pip install numpy) and run:
   python prj2.py

Q: Example output (formatted):
- Student-wise totals and averages:
  Student  1: Total = 343, Average = 85.75
  Student  2: Total = 340, Average = 85.00
  Student  3: Total = 369, Average = 92.25
  Student  4: Total = 275, Average = 68.75
  Student  5: Total = 375, Average = 93.75

- Topper : Student 5 | Total = 375 | Average = 93.75
- Lowest : Student 4 | Total = 275 | Average = 68.75
- Students scoring above 90 in any subject: 1, 3, 5
- Average marks per subject:
  Subject 1: 82.20
  Subject 2: 86.00
  Subject 3: 86.60
  Subject 4: 85.60

Q: Edge cases / assumptions?
A:
- Assumes consistent number of subjects per student.
- Expects numeric values; no NaN handling currently.
- For empty arrays the script will raise or produce warnings.

Q: Suggested improvements:
A:
- Load marks from CSV and allow custom subject names.
- Add input validation and NaN handling.
- Output to CSV or a simple report file.
- Add unit tests for computations.

Q: Contact / notes
A: Use the script as a learning example for basic NumPy aggregations and formatted printing.
