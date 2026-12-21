
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "cleaned_student_dataset.csv"
OUTPUT_PATH = BASE_DIR / "visualizations" / "student_skill_clusters.png"

df = pd.read_csv(DATA_PATH)
df = df.dropna(subset=["technical_skills"]).copy()

# Prepare technical skills
df["technical_skills"] = (
    df["technical_skills"]
    .astype(str)
    .apply(lambda x: [s.strip() for s in x.split(",") if s.strip()])
)

# Convert skills into numerical data
encoder = MultiLabelBinarizer()
X = encoder.fit_transform(df["technical_skills"])

# Apply K-Means clustering
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = model.fit_predict(X)

# Reduce dimensions using PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

# Create visualization
plt.figure(figsize=(10, 7))

for cluster in sorted(df["Cluster"].unique()):

    mask = df["Cluster"] == cluster

    plt.scatter(
        X_pca[mask, 0],
        X_pca[mask, 1],
        label=f"Cluster {cluster + 1}",
        alpha=0.6
    )

plt.title("Student Skill Clusters using K-Means and PCA")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()
plt.grid(alpha=0.3)

OUTPUT_PATH.parent.mkdir(exist_ok=True)
plt.savefig(OUTPUT_PATH, dpi=300, bbox_inches="tight")

plt.show()

print("Cluster visualization saved successfully!")
print("File:", OUTPUT_PATH)
