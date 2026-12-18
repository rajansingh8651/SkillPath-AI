
import pandas as pd
from pathlib import Path

# Project folder path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "cleaned_student_dataset.csv"


def show_student_needs_insights():

    print("\n" + "=" * 55)
    print("       STUDENT SUPPORT INSIGHTS")
    print("=" * 55)

    try:
        df = pd.read_csv(DATA_FILE)

        # Student challenges
        print("\nCommon Challenges Faced by Students:")
        print("-" * 55)
        print(df["challenges_faced"].value_counts().head(5).to_string())

        # Career support requirements
        print("\nCareer Support Needed:")
        print("-" * 55)
        print(df["career_support_needed"].value_counts().to_string())

        # Learning preferences
        print("\nPreferred Learning Methods:")
        print("-" * 55)
        print(df["preferred_learning_method"].value_counts().to_string())

        print("\n" + "=" * 55)
        print("       RECOMMENDED STUDENT SUPPORT")
        print("=" * 55)

        print("1. Attend resume-building workshops.")
        print("2. Connect with mentors and experienced professionals.")
        print("3. Improve technical skills through practical projects.")
        print("4. Explore internship opportunities.")
        print("5. Choose learning methods that suit your needs.")

    except FileNotFoundError:
        print("Error: Cleaned dataset file not found!")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    show_student_needs_insights()
