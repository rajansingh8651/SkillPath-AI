
import pandas as pd
from pathlib import Path


# ==========================================
# CAREER-SPECIFIC DATASET INSIGHTS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "cleaned_student_dataset.csv"
PATTERN_FILE = BASE_DIR / "data" / "career_skill_patterns.csv"


def show_career_insights(selected_career):

    try:
        df = pd.read_csv(DATA_FILE)
        patterns = pd.read_csv(PATTERN_FILE)

        required_columns = [
            "job_role_aspiration",
            "Career",
            "Skill",
            "Student_Count"
        ]

        if not all(column in df.columns for column in ["job_role_aspiration"]):
            print("Required career column is missing.")
            return

        if not all(column in patterns.columns for column in required_columns[1:]):
            print("Career skill patterns file has invalid columns.")
            return

        # Find selected career
        career_data = df[
            df["job_role_aspiration"].astype(str).str.strip().str.lower()
            == selected_career.strip().lower()
        ]

        print("\n" + "=" * 55)
        print("       CAREER-SPECIFIC DATASET INSIGHTS")
        print("=" * 55)

        if career_data.empty:
            print("\nNo exact matching career category found.")
            print("\nAvailable career categories:")

            for career, count in df["job_role_aspiration"].value_counts().items():
                print(career, ":", count, "students")

            return

        print("\nSelected Career:", selected_career)
        print("Students in this career group:", len(career_data))

        # Get career-specific skill patterns
        skill_data = patterns[
            patterns["Career"].astype(str).str.strip().str.lower()
            == selected_career.strip().lower()
        ].sort_values("Student_Count", ascending=False)

        if skill_data.empty:
            print("\nNo skill patterns available for this career.")
            return

        print("\nTop 5 Reported Technical Skills:")

        for _, row in skill_data.head(5).iterrows():

            skill = row["Skill"]
            count = int(row["Student_Count"])
            percentage = (count / len(career_data)) * 100

            print(
                f"{skill}: {count} students ({percentage:.1f}%)"
            )

        print("\nNote: These are self-reported skill patterns.")
        print("They do not represent verified industry requirements.")

    except FileNotFoundError as error:
        print("Required dataset file not found!")
        print("Details:", error)

    except Exception as error:
        print("Unable to generate career insights.")
        print("Details:", error)
