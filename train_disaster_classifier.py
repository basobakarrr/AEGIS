import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.dummy import DummyClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)

# =====================================
# 1. MEMUAT DATASET
# =====================================

df = pd.read_csv(
    "dataset/processed/regional_disaster_data.csv"
)

print("=" * 55)
print("AEGIS - DISASTER CLASSIFICATION")
print("=" * 55)

print("\nJumlah data awal:", len(df))

# =====================================
# 2. MEMILIH KATEGORI
# =====================================

# Gunakan kategori dengan minimal 10 sampel
category_counts = df["disaster"].value_counts()

selected_categories = category_counts[
    category_counts >= 10
].index

df = df[df["disaster"].isin(selected_categories)].copy()

print("\nKategori yang digunakan:")
print(df["disaster"].value_counts())

print("\nJumlah data setelah seleksi:", len(df))

# =====================================
# 3. MENENTUKAN FITUR DAN TARGET
# =====================================

features = [
    "year",
    "province",
    "amount"
]

X = df[features]
y = df["disaster"]

# =====================================
# 4. MEMBAGI DATA TRAINING DAN TESTING
# =====================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("\nJumlah data training:", len(X_train))
print("Jumlah data testing:", len(X_test))

# =====================================
# 5. PREPROCESSING
# =====================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "province",
            OneHotEncoder(handle_unknown="ignore"),
            ["province"]
        ),
        (
            "numeric",
            "passthrough",
            ["year", "amount"]
        )
    ]
)

# =====================================
# 6. MEMBUAT MODEL RANDOM FOREST
# =====================================

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=300,
                max_depth=8,
                min_samples_leaf=2,
                class_weight="balanced",
                random_state=42
            )
        )
    ]
)

# =====================================
# 7. TRAINING MODEL
# =====================================

print("\nMelatih model Random Forest...")

model.fit(X_train, y_train)

print("Training selesai!")

# =====================================
# 8. EVALUASI MODEL
# =====================================

predictions = model.predict(X_test)

print("\n=== HASIL EVALUASI RANDOM FOREST ===")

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

print("\nConfusion Matrix:")
print(confusion_matrix(
    y_test,
    predictions,
    labels=model.classes_
))

# =====================================
# 9. BASELINE PEMBANDING
# =====================================

baseline = DummyClassifier(
    strategy="most_frequent"
)

baseline.fit(X_train, y_train)

baseline_predictions = baseline.predict(X_test)

print("\n=== HASIL BASELINE ===")

print(
    "Baseline Accuracy:",
    round(
        accuracy_score(y_test, baseline_predictions),
        4
    )
)

print(
    "Baseline Balanced Accuracy:",
    round(
        balanced_accuracy_score(y_test, baseline_predictions),
        4
    )
)

print("\n=== EKSPERIMEN SELESAI ===")
