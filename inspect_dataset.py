
from pathlib import Path
import pandas as pd

RAW_DIR = Path("dataset/raw")

for file_path in RAW_DIR.glob("*.xlsx"):
    print("\n" + "=" * 60)
    print("FILE:", file_path.name)
    print("=" * 60)

    excel = pd.ExcelFile(file_path)

    print("\nDAFTAR SHEET:")
    print(excel.sheet_names)

    for sheet in excel.sheet_names:
        print(f"\n--- SHEET: {sheet} ---")

        df = pd.read_excel(file_path, sheet_name=sheet)

        print("Kolom:")
        print(df.columns.tolist())

        print("\n5 Data Pertama:")
        print(df.head())

        print("\nUkuran Dataset:")
        print(df.shape)
