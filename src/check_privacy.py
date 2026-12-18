
import pandas as pd
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
FILE = BASE_DIR / "data" / "cleaned_student_dataset.csv"

df = pd.read_csv(FILE)

print("=" * 55)
print("       COMPLETE DATASET PRIVACY AUDIT")
print("=" * 55)

print("\nTotal Records:", len(df))

# Check personal information patterns
patterns = {
    "Email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "Phone": r"\b(?:\+?\d{1,3}[-.\s]?)?[6-9]\d{9}\b",
    "URL": r"https?://\S+"
}

for label, pattern in patterns.items():
    count = df.astype(str).apply(
        lambda col: col.str.contains(pattern, regex=True, na=False)
    ).sum().sum()

    print(f"{label} values found:", count)

# Check unique values in text columns
print("\nUnique Values in Each Column:")
for column in df.columns:
    print(f"{column}: {df[column].nunique()}")

# Check project column values
if "projects" in df.columns:
    print("\nProject Column Values:")
    print(df["projects"].value_counts(dropna=False))

print("\nAudit completed.")
