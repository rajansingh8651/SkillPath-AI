
import pandas as pd
from pathlib import Path

# Dataset location
BASE_DIR = Path(__file__).resolve().parent.parent
FILE_PATH = BASE_DIR / "data" / "student_dataset.xlsx"

print("=" * 60)
print("       SKILLPATH AI - CAREER VS SKILLS ANALYSIS")
print("=" * 60)

try:
    # Load dataset
    df = pd.read_excel(FILE_PATH)

    # Select required columns
    df = df[["job_role_aspiration", "technical_skills"]].dropna()

    # Split multiple skills into separate rows
    df["technical_skills"] = df["technical_skills"].str.split(",")

    skill_data = df.explode("technical_skills")

    # Remove extra spaces
    skill_data["technical_skills"] = (
        skill_data["technical_skills"].str.strip()
    )

    # Count each skill for every career
    career_skill_table = pd.crosstab(
        skill_data["job_role_aspiration"],
        skill_data["technical_skills"]
    )

    print("\nSTUDENT SKILL COUNTS FOR EACH CAREER\n")
    print(career_skill_table.to_string())

    # Find the most common skill in each career
    print("\nMOST COMMON SKILL IN EACH CAREER\n")

    for career in career_skill_table.index:
        most_common_skill = career_skill_table.loc[career].idxmax()
        student_count = career_skill_table.loc[career].max()

        print(
            f"{career}: {most_common_skill} "
            f"({student_count} students)"
        )

    print("\nCareer vs Skills analysis completed!")

except FileNotFoundError:
    print("\nError: Dataset file not found!")

except KeyError:
    print("\nError: Required column not found!")

except Exception as error:
    print("\nError:", error)
