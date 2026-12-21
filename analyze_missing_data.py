import pandas as pd

df = pd.read_csv(
    "dataset/processed/regional_disaster_data.csv"
)

columns = [
    "died", "lost", "injured", "suffer", "evacuate",
    "house", "education", "health", "worship",
    "public_facilities", "office", "bridge",
    "factory", "stores"
]

print("\n=== PERSENTASE DATA KOSONG ===")
print(
    (df[columns].isnull().mean() * 100)
    .round(2)
    .sort_values(ascending=False)
)

print("\n=== DATA KOSONG PER PROVINSI ===")
print(
    df.groupby("province")[columns]
    .apply(lambda x: x.isnull().sum())
)

print("\n=== DATA KOSONG PER TAHUN ===")
print(
    df.groupby("year")[columns]
    .apply(lambda x: x.isnull().sum())
    .to_string()
)

print("\n=== JUMLAH DATA NOL ===")
print((df[columns] == 0).sum())

print("\n=== JUMLAH DATA TERSEDIA ===")
print(df[columns].notnull().sum())
