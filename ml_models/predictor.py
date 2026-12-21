from pathlib import Path
import joblib
import pandas as pd

# Lokasi model
MODEL_PATH = (
    Path(__file__).resolve().parent
    / "disaster_classifier.joblib"
)

# Load model
model = joblib.load(MODEL_PATH)


def classify_disaster(
    year,
    province,
    amount,
    died,
    injured,
    evacuate,
    house
):
    """
    Mengklasifikasikan jenis bencana
    berdasarkan data rekapitulasi.
    """

    input_data = pd.DataFrame([{
        "year": int(year),
        "province": province,
        "amount": int(amount),
        "died": died,
        "injured": injured,
        "evacuate": evacuate,
        "house": house
    }])

    prediction = model.predict(input_data)[0]

    # Probabilitas prediksi
    probabilities = model.predict_proba(input_data)[0]

    confidence = float(max(probabilities)) * 100

    return {
        "disaster_type": prediction,
        "confidence": round(confidence, 2)
    }
