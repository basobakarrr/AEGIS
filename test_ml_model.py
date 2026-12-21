from ml_models.predictor import classify_disaster

result = classify_disaster(
    year=2022,
    province="Jawa Tengah",
    amount=211,
    died=2,
    injured=0,
    evacuate=1847,
    house=741
)

print("=== HASIL PREDIKSI AEGIS ===")
print("Jenis bencana:", result["disaster_type"])
print("Confidence:", result["confidence"], "%")
