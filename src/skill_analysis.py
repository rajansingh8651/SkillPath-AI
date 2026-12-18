
import pandas as pd
from pathlib import Path

# Dataset location
BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "student_dataset.xlsx"

print("=" * 55)
print("       SKILLPATH AI - SKILL DISTRIBUTION ANALYSIS")
print("=" * 55)

try:
    # Load dataset
    df = pd.read_excel(FILE_PATH)

    # Extract technical skills
    skills = df["technical_skills"].dropna().str.split(",")

    # Convert skill lists into individual rows
    all_skills = skills.explode().str.strip()

    # Remove empty values
    all_skills = all_skills[all_skills != ""]

    # Count students mentioning each skill
    skill_counts = all_skills.value_counts()

    # Calculate percentage of students
    skill_percentage = (
        skill_counts / len(df) * 100
    ).round(2)

    # Create result table
    result = pd.DataFrame({
        "Student Count": skill_counts,
        "Percentage": skill_percentage
    })

    print("\nTECHNICAL SKILL DISTRIBUTION\n")
    print(result.to_string())

    print("\nTOTAL STUDENTS:", len(df))
    print("TOTAL SKILL TYPES:", len(skill_counts))

    # Most common skill
    print("\nMOST COMMON SKILL:", skill_counts.idxmax())
    print("STUDENT COUNT:", skill_counts.max())

    print("\nSkill distribution analysis completed!")

except FileNotFoundError:
    print("\nError: Dataset file not found!")

except KeyError:
    print("\nError: technical_skills column not found!")

except Exception as error:
    print("\nError:", error)
