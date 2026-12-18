
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder location
BASE_DIR = Path(__file__).resolve().parent.parent

FILE_PATH = BASE_DIR / "data" / "cleaned_student_dataset.csv"
OUTPUT_DIR = BASE_DIR / "visualizations"

# Create output folder if it does not exist
OUTPUT_DIR.mkdir(exist_ok=True)

print("=" * 55)
print("       SKILLPATH AI - DATA VISUALIZATION")
print("=" * 55)

try:
    # Load cleaned dataset
    df = pd.read_csv(FILE_PATH)

    # ---------------------------------
    # CHART 1: CAREER DISTRIBUTION
    # ---------------------------------

    career_counts = df["job_role_aspiration"].value_counts()

    plt.figure(figsize=(9, 6))

    plt.pie(
        career_counts,
        labels=career_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Student Career Distribution")
    plt.tight_layout()

    career_path = OUTPUT_DIR / "career_distribution.png"
    plt.savefig(career_path, dpi=300)
    plt.close()

    print("\n1. Career Distribution Pie Chart created.")

    # ---------------------------------
    # CHART 2: TECHNICAL SKILL DISTRIBUTION
    # ---------------------------------

    skills = df["technical_skills"].dropna().str.split(",")

    all_skills = skills.explode().str.strip()

    skill_counts = all_skills.value_counts()

    plt.figure(figsize=(10, 6))

    skill_counts.sort_values().plot(
        kind="bar",
        title="Technical Skills Distribution"
    )

    plt.xlabel("Technical Skills")
    plt.ylabel("Number of Students")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    skill_path = OUTPUT_DIR / "technical_skills.png"
    plt.savefig(skill_path, dpi=300)
    plt.close()

    print("2. Technical Skills Bar Chart created.")

    print("\nCHART FILE LOCATIONS")
    print("Career Chart:", career_path)
    print("Skills Chart:", skill_path)

    print("\nData visualization completed successfully!")

except FileNotFoundError:
    print("\nError: Cleaned dataset file not found!")

except Exception as error:
    print("\nError:", error)
