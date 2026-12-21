
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "cleaned_student_dataset.csv"

df = pd.read_csv(DATASET_PATH)

print("=" * 55)
print("       SKILLPATH AI - MODEL EXPERIMENT 2")
print("=" * 55)

print("\nDataset loaded:", len(df), "records")

# Select relevant features
features = [
    "technical_skills",
    "programming_languages",
    "soft_skills",
    "current_course",
    "projects"
]

target = "job_role_aspiration"

df = df.dropna(subset=[target]).copy()
df[features] = df[features].fillna("Unknown").astype(str)

X = df[features]
y = df[target]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Process text and categorical features separately
preprocessor = ColumnTransformer(
    transformers=[
        (
            "skills",
            TfidfVectorizer(),
            "technical_skills"
        ),
        (
            "languages",
            TfidfVectorizer(),
            "programming_languages"
        ),
        (
            "soft_skills",
            TfidfVectorizer(),
            "soft_skills"
        ),
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            ["current_course", "projects"]
        )
    ]
)

# Create ML pipeline
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=2000))
])

# Train model
print("\nTraining improved model...")
model.fit(X_train, y_train)

print("Training completed!")

# Predictions
y_pred = model.predict(X_test)

# Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)

print("=" * 55)
print("       EXPERIMENT 2 COMPLETED")
print("=" * 55)
