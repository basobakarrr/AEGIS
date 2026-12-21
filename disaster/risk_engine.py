def assess_disaster_risk(
    disaster_type,
    fatalities=0,
    injured=0,
    evacuated=0,
    houses_damaged=0
):
    """
    Baseline penilaian risiko berbasis aturan.
    Bukan model Machine Learning dan bukan penilaian resmi BPBD.
    """

    score = 0

    # Bobot dampak korban
    score += fatalities * 10
    score += injured * 3
    score += evacuated * 0.5
    score += houses_damaged * 1

    # Faktor jenis bencana
    disaster_weights = {
        "tsunami": 20,
        "gempa": 15,
        "tanah_longsor": 12,
        "banjir": 10,
        "kebakaran": 10,
        "angin_topan": 10,
        "kekeringan": 8,
        "lainnya": 5,
    }

    score += disaster_weights.get(disaster_type, 5)

    # Kategori hasil baseline
    if score >= 100:
        risk_level = "kritis"
    elif score >= 50:
        risk_level = "tinggi"
    elif score >= 20:
        risk_level = "sedang"
    else:
        risk_level = "rendah"

    return {
        "score": round(score, 2),
        "risk_level": risk_level,
    }
