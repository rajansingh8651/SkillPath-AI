
import pandas as pd
from pathlib import Path


# ==========================================
# CAREER-SPECIFIC DATASET INSIGHTS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "cleaned_student_dataset.csv"


def show_career_insights(selected_career):

    try:
        df = pd.read_csv(DATA_FILE)

        required_columns = [
            "job_role_aspiration",
            "technical_skills"
        ]

        if not all(column in df.columns for column in required_columns):
            print("Required dataset columns are missing.")
            return

        # Filter selected career
        career_data = df[
            df["job_role_aspiration"].astype(str).str.strip().str.lower()
            == selected_career.strip().lower()
        ]

        print("\n" + "=" * 55)
        print("       CAREER-SPECIFIC DATASET INSIGHTS")
        print("=" * 55)

        if career_data.empty:

            print("\nNo exact matching career category found.")
            print("Available career categories:")

            for career, count in df["job_role_aspiration"].value_counts().items():
                print(career, ":", count, "students")

            print("\nShowing overall dataset skill trends instead.")

            analysis_data = df

        else:

            print("\nSelected Career:", selected_career)
            print("Students in this career group:", len(career_data))

            analysis_data = career_data

        # Split combined skills into individual skills
        all_skills = (
            analysis_data["technical_skills"]
            .dropna()
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        # Remove empty values
        all_skills = all_skills[all_skills != ""]

        # Count individual skills
        skill_counts = all_skills.value_counts()

        print("\nMost Reported Technical Skills:")

        for skill, count in skill_counts.head(5).items():

            percentage = (count / len(analysis_data)) * 100

            print(
                f"{skill}: {count} students ({percentage:.1f}%)"
            )

        print("\nNote: These are self-reported skill counts.")
        print("They do not measure actual skill proficiency.")

    except FileNotFoundError:
        print("Error: Cleaned dataset not found!")

    except Exception as error:
        print("Unable to generate career insights.")
        print("Details:", error)
