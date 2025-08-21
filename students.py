import pandas as pd
from pathlib import Path

# ===== 1) Load CSV =====
csv_path = Path(r"C:\Users\ABID COMPUTERS\Downloads\internship\task week 4\task 2\students.csv")  # if it’s elsewhere, put the full path here "C:\Users\ABID COMPUTERS\Downloads\internship\task week 4\task 2\students.csv"
df = pd.read_csv(csv_path)

print("=== Original data (first 5 rows) ===")
print(df.head(), "\n")

# ===== 2) Basic cleaning =====
# - strip whitespace in column names
df.columns = [c.strip() for c in df.columns]

# - drop rows that are entirely empty
df = df.dropna(how="all")

# - drop exact duplicate rows
df = df.drop_duplicates()

# ===== 3) Identify subject columns (numeric marks) =====
# Common non-subject columns you might have; adjust if needed
non_subject_keys = {"name", "student", "student_name", "roll", "roll_no", "id"}
maybe_subject_cols = [c for c in df.columns if c.lower() not in non_subject_keys]

# convert possible subject columns to numeric (errors become NaN)
for c in maybe_subject_cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")

# keep only columns that are now numeric (actual mark columns)
subject_cols = df.select_dtypes(include="number").columns.tolist()

if not subject_cols:
    raise ValueError("No numeric subject columns found. Check your CSV headers/data types.")

# ===== 4) Handle missing / invalid marks =====
# fill NaN in each subject with that subject's mean
df[subject_cols] = df[subject_cols].fillna(df[subject_cols].mean())

# (optional) If marks must be 0–100, clip outliers:
# df[subject_cols] = df[subject_cols].clip(lower=0, upper=100)

print("=== Cleaned data preview (first 5 rows) ===")
print(df.head(), "\n")

# ===== 5) Compute averages per subject =====
avg_marks = df[subject_cols].mean()

print("=== Average marks for each subject ===")
for subject, avg in avg_marks.items():
    print(f"{subject}: {avg:.2f}")

# ===== 6) Save cleaned data =====
out_path = csv_path.with_name("students_cleaned.csv")
df.to_csv(out_path, index=False)
print(f"\n✅ Cleaned file saved as: {out_path}")
