import pandas as pd
import joblib
from pathlib import Path

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier

# 1. Load dataset
df = pd.read_csv(
    "dataset/processed/regional_disaster_data.csv"
)

# 2. Pilih kategori eksperimen
counts = df["disaster"].value_counts()
selected = counts[counts >= 10].index
df = df[df["disaster"].isin(selected)].copy()

# 3. Fitur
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

# 4. Preprocessing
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

# 5. Model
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

# 6. Training seluruh data
model.fit(X, y)

# 7. Simpan model
model_dir = Path("ml_models")
model_dir.mkdir(exist_ok=True)

model_path = model_dir / "disaster_classifier.joblib"

joblib.dump(model, model_path)

print("=" * 50)
print("MODEL AEGIS BERHASIL DISIMPAN")
print("=" * 50)
print("Lokasi:", model_path)
print("Jumlah data training:", len(X))
print("Jumlah kategori:", len(model.classes_))
print("Kategori:", list(model.classes_))
