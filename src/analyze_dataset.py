import pandas as pd
from pathlib import Path

# Dataset file location
BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "student_dataset.xlsx"

print("=" * 50)
print("       SKILLPATH AI - DATASET ANALYSIS")
print("=" * 50)

# Read Excel dataset
try:
    df = pd.read_excel(FILE_PATH)

    # Remove extra spaces from column names
    df.columns = df.columns.astype(str).str.strip()

    # Basic dataset information
    print("\n1. DATASET INFORMATION")

    print("Total Students:", df.shape[0])
    print("Total Columns:", df.shape[1])

    print("\n2. COLUMN NAMES")

    for column in df.columns:
        print("-", column)

    # Data types
    print("\n3. DATA TYPES")
    print(df.dtypes)

    # Missing values
    print("\n4. MISSING VALUES")
    print(df.isnull().sum())

    # Duplicate rows
    print("\n5. DUPLICATE ROWS")
    print("Duplicates:", df.duplicated().sum())

    # Display sample records without personal identifiers
    print("\n6. SAMPLE STUDENT RECORDS")

    safe_df = df.drop(
        columns=["name", "email_id"],
        errors="ignore"
    )

    print(safe_df.head(5).to_string(index=False))

    print("\nDataset analysis completed successfully!")

except FileNotFoundError:
    print("Error: Dataset file not found!")

except Exception as error:
    print("Error:", error)
