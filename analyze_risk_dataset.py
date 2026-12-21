import pandas as pd

DATASET_PATH = "dataset/risk/aegis_risk_dataset.csv"

df = pd.read_csv(DATASET_PATH)

print("\n===================================")
print(" AEGIS RISK DATASET QUALITY CHECK")
print("===================================")

# 1. Total data
print("\n1. Total data:", len(df))

# 2. Distribusi risiko
print("\n2. Distribusi risiko:")
print(df["risk_level"].value_counts())

# 3. Distribusi jenis bencana
print("\n3. Distribusi jenis bencana:")
print(df["disaster_type"].value_counts())

# 4. Variasi fitur numerik
numeric_features = [
    "fatalities",
    "injured",
    "evacuated",
    "houses_damaged"
]

print("\n4. Variasi data dampak:")

for feature in numeric_features:
    print(
        feature,
        "-> unique values:",
        df[feature].nunique(),
        "| minimum:",
        df[feature].min(),
        "| maximum:",
        df[feature].max()
    )

# 5. Kelengkapan empat kelas risiko
expected_classes = [
    "rendah",
    "sedang",
    "tinggi",
    "kritis"
]

print("\n5. Kelengkapan kelas risiko:")

for category in expected_classes:
    total = (df["risk_level"] == category).sum()

    print(category, ":", total)

# 6. Pemeriksaan kesiapan training
print("\n6. Evaluasi kesiapan:")

if len(df) < 100:
    print("- Data masih terlalu sedikit untuk training.")

if df["risk_level"].nunique() < 4:
    print("- Belum semua kelas risiko tersedia.")

if (df[numeric_features].nunique() == 1).any():
    print("- Ada fitur dampak yang tidak memiliki variasi.")

if len(df) >= 100 and df["risk_level"].nunique() == 4:
    print("- Dataset memenuhi pemeriksaan awal jumlah dan kelas.")
    print("- Tetap perlu evaluasi distribusi, kualitas label, dan validasi.")

print("\n===================================")
print(" ANALYSIS COMPLETED")
print("===================================")
