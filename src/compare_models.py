
import pandas as pd
from pathlib import Path

from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.dummy import DummyClassifier


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "cleaned_student_dataset.csv"

df = pd.read_csv(DATASET_PATH)
df = df.dropna(subset=["job_role_aspiration"]).copy()

print("=" * 55)
print("       SKILLPATH AI - MODEL COMPARISON")
print("=" * 55)

print("Total records:", len(df))

# Target
y = df["job_role_aspiration"].astype(str)

# Experiment 1: Technical skills + programming languages
X1 = (
    df["technical_skills"].fillna("").astype(str)
    + " "
    + df["programming_languages"].fillna("").astype(str)
)

model1 = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Experiment 2: Additional features
features = [
    "technical_skills",
    "programming_languages",
    "soft_skills",
    "current_course",
    "projects"
]

X2 = df[features].fillna("Unknown").astype(str)

preprocessor = ColumnTransformer([
    ("technical", TfidfVectorizer(), "technical_skills"),
    ("languages", TfidfVectorizer(), "programming_languages"),
    ("soft", TfidfVectorizer(), "soft_skills"),
    ("categorical", OneHotEncoder(handle_unknown="ignore"),
     ["current_course", "projects"])
])

model2 = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=2000))
])

# Simple baseline
baseline = DummyClassifier(strategy="most_frequent")

# Five-fold evaluation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

models = [
    ("Baseline", baseline, X1),
    ("Experiment 1", model1, X1),
    ("Experiment 2", model2, X2)
]

print("\n5-Fold Cross Validation Results")

for name, model, X in models:
    scores = cross_val_score(
        model,
        X,
        y,
        cv=cv,
        scoring="accuracy"
    )

    print("\n", name)
    print("Fold accuracies:", scores.round(3))
    print("Average accuracy:", round(scores.mean() * 100, 2), "%")
    print("Standard deviation:", round(scores.std() * 100, 2), "%")

print("\n" + "=" * 55)
print("       COMPARISON COMPLETED")
print("=" * 55)
