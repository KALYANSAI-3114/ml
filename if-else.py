import pandas as pd

# Read csv file
df = pd.read_csv("students.csv")

# Function to assign grade
def assign_grade(sub1, sub2):
    avg = (sub1 + sub2) / 2

    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "D"

# Fill missing grades
for index, row in df.iterrows():
    if pd.isna(row["grade"]):
        df.at[index, "grade"] = assign_grade(row["sub1"], row["sub2"])

# Save updated file
df.to_csv("students_updated.csv", index=False)

print("Grades updated successfully!")