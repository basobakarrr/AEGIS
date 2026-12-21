import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report
)

# 1. Load dataset
df = pd.read_csv(
    "dataset/processed/regional_disaster_data.csv"
)

# 2. Pilih kategori dengan minimal 10 data
counts = df["disaster"].value_counts()
selected = counts[counts >= 10].index
df = df[df["disaster"].isin(selected)].copy()

# 3. Tentukan fitur
numeric_features = [
    "year",
    "amount",
    "died",
    "injured",
    "evacuate",
    "house"
]

categorical_features = ["province"]

X = df[numeric_features + categorical_features]
y = df["disaster"]

# 4. Bagi data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# 5. Preprocessing numerik
numeric_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(
            strategy="median",
            add_indicator=True
        )
    )
])

# 6. Preprocessing kategori
categorical_pipeline = Pipeline([
    (
        "onehot",
        OneHotEncoder(handle_unknown="ignore")
    )
])

preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)
])

# 7. Model
model = Pipeline([
    ("preprocessor", preprocessor),
    (
        "classifier",
        RandomForestClassifier(
            n_estimators=500,
            max_depth=10,
            min_samples_leaf=2,
            class_weight="balanced",
            random_state=42
        )
    )
])

# 8. Training
print("Melatih Random Forest V2...")
model.fit(X_train, y_train)

# 9. Evaluasi
predictions = model.predict(X_test)

print("\n=== HASIL RANDOM FOREST V2 ===")

print(
    "Accuracy:",
    round(accuracy_score(y_test, predictions), 4)
)

print(
    "Balanced Accuracy:",
    round(balanced_accuracy_score(y_test, predictions), 4)
)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)

print("\n=== EKSPERIMEN V2 SELESAI ===")
