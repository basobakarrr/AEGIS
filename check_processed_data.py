import pandas as pd
from pathlib import Path

folder = Path("dataset/processed")

files = {
    "REGIONAL": folder / "regional_disaster_data.csv",
    "NASIONAL": folder / "national_disaster_data.csv"
}

for name, path in files.items():
    print("\n" + "=" * 60)
    print(f"PEMERIKSAAN DATA {name}")
    print("=" * 60)

    df = pd.read_csv(path)

    print("\nUkuran dataset:", df.shape)

    print("\nInformasi kolom:")
    print(df.info())

    print("\nJumlah data kosong:")
    print(df.isnull().sum())

    print("\nJenis bencana:")
    print(df["disaster"].value_counts())

    print("\nRentang tahun:")
    print(df["year"].min(), "-", df["year"].max())

    if name == "REGIONAL":
        print("\nJumlah data per provinsi:")
        print(df["province"].value_counts())

        print("\nJumlah data per tahun:")
        print(df["year"].value_counts().sort_index())

    print("\nLima data terakhir:")
    print(df.tail().to_string(index=False))
