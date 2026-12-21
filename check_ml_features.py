import pandas as pd

df = pd.read_csv(
    "dataset/processed/regional_disaster_data.csv"
)

features = [
    "year",
    "province",
    "amount",
    "died",
    "injured",
    "evacuate",
    "house"
]

print("=== PEMERIKSAAN FITUR ML ===")

print("\nJumlah seluruh data:", len(df))

print("\nJumlah data kosong setiap fitur:")
print(df[features].isnull().sum())

print("\nJumlah baris lengkap untuk seluruh fitur:")
complete = df.dropna(subset=features)

print(len(complete))

print("\nDistribusi jenis bencana:")
print(df["disaster"].value_counts())

print("\nDistribusi jenis bencana pada data lengkap:")
print(complete["disaster"].value_counts())

print("\nJumlah kategori bencana:")
print(df["disaster"].nunique())

print("\nPersentase data yang dapat digunakan:")
print(round(len(complete) / len(df) * 100, 2), "%")
