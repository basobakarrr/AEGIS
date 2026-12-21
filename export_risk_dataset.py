import os
import django
import pandas as pd

# Setup Django
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "aegis.settings"
)

django.setup()

from disaster.models import DisasterReport


def export_risk_dataset():

    reports = DisasterReport.objects.all().values(
        "id",
        "title",
        "disaster_type",
        "description",
        "location",
        "latitude",
        "longitude",
        "fatalities",
        "injured",
        "evacuated",
        "houses_damaged",
        "risk_level",
        "status",
        "reported_at",
    )

    df = pd.DataFrame(list(reports))

    if df.empty:
        print("Dataset masih kosong.")
        return

    # Buat folder output
    os.makedirs("dataset/risk", exist_ok=True)

    # Export CSV
    output_path = "dataset/risk/aegis_risk_dataset.csv"

    df.to_csv(output_path, index=False)

    print("\n===== AEGIS RISK DATASET =====")
    print("Total data:", len(df))

    print("\nDistribusi risiko:")
    print(df["risk_level"].value_counts())

    print("\nData kosong:")
    print(df.isnull().sum())

    print("\nDuplikat:")
    print(df.duplicated().sum())

    print("\nDataset berhasil diekspor:")
    print(output_path)


if __name__ == "__main__":
    export_risk_dataset()
