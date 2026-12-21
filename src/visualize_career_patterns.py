
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "career_skill_patterns.csv"
OUTPUT_PATH = BASE_DIR / "visualizations" / "career_skill_patterns.png"

df = pd.read_csv(DATA_PATH)

careers = df["Career"].unique()

fig, axes = plt.subplots(
    nrows=3,
    ncols=2,
    figsize=(14, 12)
)

axes = axes.flatten()

for i, career in enumerate(careers):
    career_data = (
        df[df["Career"] == career]
        .head(5)
        .sort_values("Student_Count")
    )

    axes[i].barh(
        career_data["Skill"],
        career_data["Student_Count"]
    )

    axes[i].set_title(career)
    axes[i].set_xlabel("Number of Students")
    axes[i].set_ylabel("Technical Skills")

fig.suptitle(
    "Top Technical Skills by Career Aspiration",
    fontsize=16
)

plt.tight_layout()

OUTPUT_PATH.parent.mkdir(exist_ok=True)
plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches="tight")

plt.show()

print("Career skill visualization saved successfully!")
print("File:", OUTPUT_PATH)
