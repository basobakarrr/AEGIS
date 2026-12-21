import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report
)

# 1. Load data
df = pd.read_csv(
    "dataset/processed/regional_disaster_data.csv"
)

# 2. Pilih kategori dengan minimal 10 sampel
counts = df["disaster"].value_counts()
selected = counts[counts >= 10].index

df = df[df["disaster"].isin(selected)].copy()

# 3. Pisahkan berdasarkan waktu
train = df[df["year"] <= 2018].copy()
test = df[df["year"] >= 2019].copy()

print("Jumlah training:", len(train))
print("Jumlah testing:", len(test))

print("\nDistribusi kategori training:")
print(train["disaster"].value_counts())

print("\nDistribusi kategori testing:")
print(test["disaster"].value_counts())

# 4. Fitur dan target
numeric_features = [
    "year",
    "amount",
    "died",
    "injured",
    "evacuate",
    "house"
]

categorical_features = ["province"]

X_train = train[numeric_features + categorical_features]
y_train = train["disaster"]

X_test = test[numeric_features + categorical_features]
y_test = test["disaster"]

# 5. Preprocessing
numeric_pipeline = Pipeline([
    (
        "imputer",
        SimpleImputer(
            strategy="median",
            add_indicator=True
        )
    )
])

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

# 6. Model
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

# 7. Training
model.fit(X_train, y_train)

# 8. Prediksi
predictions = model.predict(X_test)

# 9. Evaluasi
print("\n=== HASIL TEMPORAL TESTING ===")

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

print("\n=== PENGUJIAN SELESAI ===")
