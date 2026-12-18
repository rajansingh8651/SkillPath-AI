
import pandas as pd
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "student_dataset.xlsx"
OUTPUT_FILE = BASE_DIR / "data" / "cleaned_student_dataset.csv"

print("=" * 55)
print("       SKILLPATH AI - DATA CLEANING")
print("=" * 55)

try:
    # Load original dataset
    df = pd.read_excel(INPUT_FILE)

    print("\n1. ORIGINAL DATASET")
    print("Total records:", len(df))
    print("Total columns:", len(df.columns))

    # Remove personal information
    df = df.drop(
        columns=["name", "email_id"],
        errors="ignore"
    )

    # Clean column names
    df.columns = (
        df.columns.astype(str).str.strip().str.lower()
    )

    # Remove extra spaces from text values
    text_columns = df.select_dtypes(
        include=["object", "str"]
    ).columns

    for column in text_columns:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

    # Standardize comma-separated skill lists
    list_columns = [
        "technical_skills",
        "programming_languages",
        "soft_skills"
    ]

    for column in list_columns:
        if column in df.columns:
            df[column] = df[column].apply(
                lambda value: ", ".join(
                    item.strip()
                    for item in value.split(",")
                    if item.strip()
                ) if pd.notna(value) else value
            )

    # Convert rating columns into numeric values
    for column in ["rating", "rating.1"]:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

    # Check duplicate records
    duplicate_count = df.duplicated().sum()
    df = df.drop_duplicates()

    # Save cleaned dataset
    df.to_csv(OUTPUT_FILE, index=False)

    print("\n2. CLEANING RESULTS")
    print("Duplicate records found:", duplicate_count)
    print("Records after cleaning:", len(df))
    print("Personal information removed: Yes")

    print("\n3. MISSING VALUES AFTER CLEANING")
    print(df.isnull().sum().to_string())

    print("\n4. CLEANED DATASET PREVIEW")
    print(df.head(5).to_string(index=False))

    print("\n5. OUTPUT FILE")
    print("Saved at:", OUTPUT_FILE)

    print("\nData cleaning completed successfully!")

except FileNotFoundError:
    print("\nError: Original dataset file not found!")

except Exception as error:
    print("\nError:", error)
