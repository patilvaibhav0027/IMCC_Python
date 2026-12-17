# #17 december 2026
# Swapnaja Mam 


import numpy as np
import matplotlib.pyplot as plt

# Sample data (replace these with your actual arrays)
marks = np.array([
    [78, 85, 90, 72, 88],
    [65, 70, 75, 60, 68],
    [92, 88, 95, 90, 94],
    [55, 60, 58, 62, 50],
    [80, 75, 82, 78, 84],
])
sub_avg = np.mean(marks, axis=0)   # 5 subjects
stud_avg = np.mean(marks, axis=1)  # 5 students

# Scatter plot 1 - student performance
plt.scatter(
    sub_avg,
    stud_avg,
    color="orange",
    s=100
)
plt.title("Scatter plot demonstration")
plt.xlabel("Subject average")
plt.ylabel("Student average")
plt.grid(True)
plt.show()

# Scatter plot 2 - study hours vs marks
study_hrs = np.array([1, 2, 3, 4, 5, 6, 7])
stud_marks = np.array([40, 78, 56, 85, 60, 96, 74])
plt.scatter(study_hrs, stud_marks, color="green")
plt.title("Study hours vs marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

# Histogram
all_marks = marks.flatten()
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("Distribution of students marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

