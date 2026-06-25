"""Lab 4: Notebook-style pandas demonstration.

You can run this as a script or paste the main DataFrame section into a Jupyter notebook cell.
"""

import pandas as pd

students = pd.DataFrame({
    "student_id": [1001, 1002, 1003, 1004, 1005],
    "course": ["ENG 101", "MAT 110", "BIO 220", "HIS 150", "ART 130"],
    "grade": [88, 76, 91, 82, 95],
})

print(students)
