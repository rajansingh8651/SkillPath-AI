
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "cleaned_student_dataset.csv"
OUTPUT_PATH = BASE_DIR / "data" / "student_skill_clusters.csv"
SUMMARY_PATH = BASE_DIR / "data" / "cluster_summary.csv"

df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("       SKILLPATH AI - STUDENT SKILL CLUSTERING")
print("=" * 60)

# Prepare skill data
df = df.dropna(subset=["technical_skills"]).copy()

df["technical_skills"] = (
    df["technical_skills"]
    .astype(str)
    .apply(
        lambda x: [
            skill.strip()
            for skill in x.split(",")
            if skill.strip()
        ]
    )
)

# Convert skills into numerical features
encoder = MultiLabelBinarizer()
X = encoder.fit_transform(df["technical_skills"])

print("\nTotal students:", len(df))
print("Unique technical skills:", len(encoder.classes_))

# Find the best number of clusters
results = []

print("\nTesting different cluster counts:")

for k in range(2, 6):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X)
    score = silhouette_score(X, labels)

    results.append((k, score))

    print(f"{k} Clusters -> Silhouette Score: {score:.4f}")

# Select the best cluster count
best_k, best_score = max(
    results,
    key=lambda item: item[1]
)

print("\nBest number of clusters:", best_k)
print("Best Silhouette Score:", round(best_score, 4))

# Train final model
final_model = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

df["Skill_Cluster"] = final_model.fit_predict(X)

# Save anonymous cluster assignments
student_results = pd.DataFrame({
    "Student_Row_ID": range(1, len(df) + 1),
    "Skill_Cluster": df["Skill_Cluster"].values + 1
})

OUTPUT_PATH.parent.mkdir(exist_ok=True)

student_results.to_csv(
    OUTPUT_PATH,
    index=False
)

# Generate cluster summary
summary_records = []

print("\n" + "=" * 60)
print("             CLUSTER ANALYSIS")
print("=" * 60)

for cluster in sorted(df["Skill_Cluster"].unique()):

    cluster_data = df[df["Skill_Cluster"] == cluster]

    skill_counts = {}

    for skills in cluster_data["technical_skills"]:

        for skill in skills:
            skill_counts[skill] = (
                skill_counts.get(skill, 0) + 1
            )

    top_skills = sorted(
        skill_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )[:5]

    print(f"\nCluster {cluster + 1}")
    print("-" * 45)
    print("Number of students:", len(cluster_data))

    for skill, count in top_skills:

        print(f"{skill}: {count}")

        summary_records.append({
            "Cluster": cluster + 1,
            "Skill": skill,
            "Student_Count": count
        })

# Save cluster summary
summary = pd.DataFrame(summary_records)

summary.to_csv(
    SUMMARY_PATH,
    index=False
)

print("\n" + "=" * 60)
print("       CLUSTERING COMPLETED")
print("=" * 60)

print("\nFiles saved successfully:")
print(OUTPUT_PATH)
print(SUMMARY_PATH)
