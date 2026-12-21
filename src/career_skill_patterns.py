
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "cleaned_student_dataset.csv"
OUTPUT_PATH = BASE_DIR / "data" / "career_skill_patterns.csv"

df = pd.read_csv(DATASET_PATH)
df = df.dropna(subset=["job_role_aspiration"])

records = []

for _, row in df.iterrows():
    career = row["job_role_aspiration"]
    skills = str(row["technical_skills"]).split(",")

    for skill in skills:
        skill = skill.strip()

        if skill and skill.lower() != "nan":
            records.append({
                "Career": career,
                "Skill": skill
            })

patterns = pd.DataFrame(records)

summary = (
    patterns.groupby(["Career", "Skill"])
    .size()
    .reset_index(name="Student_Count")
    .sort_values(
        ["Career", "Student_Count"],
        ascending=[True, False]
    )
)

summary.to_csv(OUTPUT_PATH, index=False)

print("Career skill patterns saved successfully!")
print("File:", OUTPUT_PATH)
print("\nTop 5 skills for each career:")

for career in summary["Career"].unique():
    print("\n", career)
    print(
        summary[summary["Career"] == career]
        .head(5)[["Skill", "Student_Count"]]
        .to_string(index=False)
    )
