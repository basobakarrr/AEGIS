from pathlib import Path
import pandas as pd
import re

RAW_DIR = Path("dataset/raw")
PROCESSED_DIR = Path("dataset/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Nama kolom berdasarkan struktur Excel
COLUMNS = [
    "disaster",
    "amount",
    "died",
    "lost",
    "injured",
    "suffer",
    "evacuate",
    "house",
    "education",
    "health",
    "worship",
    "public_facilities",
    "office",
    "bridge",
    "factory",
    "stores",
]


def clean_regional_dataset(filename, province):
    file_path = RAW_DIR / filename
    excel = pd.ExcelFile(file_path)

    all_data = []

    for sheet in excel.sheet_names:
        if sheet == "All Data":
            continue

        if not str(sheet).isdigit():
            continue

        year = int(sheet)
        raw = pd.read_excel(
            file_path,
            sheet_name=sheet,
            header=None
        )

        # Cari posisi header Disaster
        header_row = None
        disaster_col = None

        for i in range(min(5, len(raw))):
            for j, value in enumerate(raw.iloc[i]):
                if str(value).strip().lower() == "disaster":
                    header_row = i
                    disaster_col = j
                    break
            if header_row is not None:
                break

        if header_row is None:
            print(f"Header tidak ditemukan: {province} {year}")
            continue

        # Ambil data setelah dua baris header/kode
        data = raw.iloc[header_row + 3:, disaster_col:disaster_col + 16].copy()
        data.columns = COLUMNS

        # Bersihkan jenis bencana
        data["disaster"] = data["disaster"].astype("string").str.strip()

        # Ambil baris jenis bencana berkode, misalnya 101. FLOOD
        data = data[
            data["disaster"].str.match(r"^\d{3}\.", na=False)
        ].copy()

        # Hilangkan kode angka di depan nama bencana
        data["disaster"] = data["disaster"].str.replace(
            r"^\d{3}\.\s*",
            "",
            regex=True
        ).str.strip()

        # Ubah kolom angka menjadi numerik
        numeric_columns = COLUMNS[1:]

        for column in numeric_columns:
            data[column] = pd.to_numeric(
                data[column],
                errors="coerce"
            )

        data["year"] = year
        data["province"] = province

        all_data.append(data)

    if all_data:
        return pd.concat(all_data, ignore_index=True)

    return pd.DataFrame()


# 1. Jawa Tengah
central = clean_regional_dataset(
    "13. Central Java Disaster Dataset.xlsx",
    "Jawa Tengah"
)

# 2. Jawa Timur
east = clean_regional_dataset(
    "15. East Java Disaster Dataset.xlsx",
    "Jawa Timur"
)

regional = pd.concat(
    [central, east],
    ignore_index=True
)

regional = regional[
    ["year", "province"] + COLUMNS
]

regional.to_csv(
    PROCESSED_DIR / "regional_disaster_data.csv",
    index=False
)

# 3. Dataset nasional
national_file = (
    RAW_DIR /
    "jumlah-kejadian-bencana-menurut-jenis-bencana-tahun-2010-2024.xlsx"
)

national = pd.read_excel(
    national_file,
    sheet_name="Jumlah Bencana 2010-2024",
    header=1
)

national = national.rename(
    columns={"JENIS BENCANA": "disaster"}
)

national = national.dropna(subset=["disaster"])

national_long = national.melt(
    id_vars=["disaster"],
    var_name="year",
    value_name="amount"
)

national_long["year"] = pd.to_numeric(
    national_long["year"],
    errors="coerce"
)

national_long["amount"] = pd.to_numeric(
    national_long["amount"],
    errors="coerce"
)

national_long = national_long.dropna(
    subset=["year", "amount"]
)

national_long["year"] = national_long["year"].astype(int)

national_long.to_csv(
    PROCESSED_DIR / "national_disaster_data.csv",
    index=False
)

# 4. Tampilkan hasil
print("\n" + "=" * 50)
print("PREPROCESSING SELESAI")
print("=" * 50)

print("\nDATA REGIONAL")
print("Jumlah baris:", len(regional))
print(regional.head().to_string(index=False))

print("\nDATA NASIONAL")
print("Jumlah baris:", len(national_long))
print(national_long.head().to_string(index=False))

print("\nFile berhasil disimpan di:", PROCESSED_DIR)
