import joblib
import pandas as pd

from .risk_engine import assess_disaster_risk
from pathlib import Path
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .models import DisasterReport
from .forms import DisasterReportForm
from data_structures.tree import BinarySearchTree



def dashboard(request):
    reports = DisasterReport.objects.all()

    total_reports = reports.count()

    critical_reports = reports.filter(
        risk_level='kritis'
    ).count()

    # Mengambil laporan yang memiliki koordinat
    mapped_reports = reports.filter(
        latitude__isnull=False,
        longitude__isnull=False
    ).exclude(
        latitude=0,
        longitude=0
    )

    # Menghitung jumlah laporan berdasarkan tingkat risiko
    risk_summary = []

    for code, label in DisasterReport.RISK_CHOICES:
        count = reports.filter(risk_level=code).count()

        percentage = (
            round((count / total_reports) * 100)
            if total_reports > 0 else 0
        )

        risk_summary.append({
            'code': code,
            'label': label,
            'count': count,
            'percentage': percentage,
        })

    # Laporan dengan prioritas risiko tertinggi
    priority_reports = reports.filter(
        risk_level__in=['tinggi', 'kritis']
    ).order_by('-reported_at')[:5]

    context = {
        'total_reports': total_reports,
        'critical_reports': critical_reports,

        'mapped_reports': list(
            mapped_reports.values(
                'id',
                'title',
                'disaster_type',
                'location',
                'latitude',
                'longitude',
                'risk_level',
                'status'
            )
        ),

        'mapped_count': mapped_reports.count(),
        'risk_summary': risk_summary,
        'priority_reports': priority_reports,
    }

    return render(request, 'dashboard.html', context)


def disaster_reports(request):
    search = request.GET.get('search', '')
    disaster_type = request.GET.get('disaster_type', '')
    risk_level = request.GET.get('risk_level', '')

    if request.method == 'POST':
        form = DisasterReportForm(request.POST)

        if form.is_valid():
            # Simpan sementara, belum masuk database
            report = form.save(commit=False)

            # Hitung rekomendasi risiko
            assessment = assess_disaster_risk(
                disaster_type=report.disaster_type,
                fatalities=report.fatalities,
                injured=report.injured,
                evacuated=report.evacuated,
                houses_damaged=report.houses_damaged,
            )

            # Simpan hasil Risk Engine
            report.risk_score = assessment['score']
            report.suggested_risk_level = assessment['risk_level']

            # Simpan laporan
            # risk_level tetap mengikuti pilihan petugas
            report.save()

            messages.success(
                request,
                (
                    f"Laporan berhasil disimpan. "
                    f"Skor rekomendasi: {report.risk_score}. "
                    f"Rekomendasi risiko: "
                    f"{report.get_suggested_risk_level_display()}."
                )
            )

            return redirect('disaster_reports')

    else:
        form = DisasterReportForm()

    # Mengambil laporan dari database
    reports = DisasterReport.objects.all()

    # Mengurutkan laporan menggunakan BST
    report_tree = BinarySearchTree()

    for report in reports:
        report_tree.insert(report.id, report)

    sorted_reports = report_tree.inorder()

    reports = [
        report for key, report in sorted_reports
    ]

    # Pencarian judul dan lokasi
    if search:
        reports = [
            report for report in reports
            if search.lower() in report.title.lower()
            or search.lower() in report.location.lower()
        ]

    # Filter jenis bencana
    if disaster_type:
        reports = [
            report for report in reports
            if report.disaster_type == disaster_type
        ]

    # Filter risiko petugas
    if risk_level:
        reports = [
            report for report in reports
            if report.risk_level == risk_level
        ]

    context = {
        'form': form,
        'reports': reports,
        'search': search,
        'selected_disaster_type': disaster_type,
        'selected_risk_level': risk_level,
        'disaster_choices': DisasterReport.DISASTER_CHOICES,
        'risk_choices': DisasterReport.RISK_CHOICES,
    }

    return render(
        request,
        'disaster_reports.html',
        context
    )


from django.views.decorators.http import require_POST


@require_POST
def update_report_status(request, report_id):
    report = get_object_or_404(DisasterReport, id=report_id)

    new_status = request.POST.get('status')

    valid_statuses = dict(DisasterReport.STATUS_CHOICES)

    if new_status in valid_statuses:
        report.status = new_status
        report.save(update_fields=['status'])

    return redirect('disaster_reports')

def disaster_map(request):
    reports = DisasterReport.objects.all()

    mapped_reports = reports.filter(
        latitude__isnull=False,
        longitude__isnull=False
    ).exclude(
        latitude=0,
        longitude=0
    )

    disaster_type_stats = {}

    for code, label in DisasterReport.DISASTER_CHOICES:
        disaster_type_stats[label] = reports.filter(
            disaster_type=code
        ).count()

    risk_stats = {}

    for code, label in DisasterReport.RISK_CHOICES:
        risk_stats[label] = reports.filter(
            risk_level=code
        ).count()

    context = {
        'total_reports': reports.count(),
        'total_locations': reports.values('location').distinct().count(),
        'critical_locations': reports.filter(
            risk_level='kritis'
        ).count(),
        'mapped_reports': mapped_reports.count(),

        'disaster_type_stats': disaster_type_stats,
        'risk_stats': risk_stats,

        'analytics_reports': list(
            reports.values('disaster_type', 'risk_level')
        ),

        # Data laporan untuk ditampilkan pada peta
        'map_reports': list(
            mapped_reports.values(
                'id',
                'title',
                'disaster_type',
                'location',
                'latitude',
                'longitude',
                'risk_level',
                'status'
            )
        ),
    }

    return render(request, 'disaster_map.html', context)


def ai_analysis(request):
    reports = list(DisasterReport.objects.all())

    # ==========================================
    # 1. LOAD MODEL MACHINE LEARNING
    # ==========================================

    model_path = (
        Path(__file__).resolve().parent.parent
        / "ml_models"
        / "disaster_classifier.joblib"
    )

    prediction_result = None
    prediction_error = None

    prediction_values = {
        'year': request.POST.get('year', ''),
        'amount': request.POST.get('amount', ''),
        'died': request.POST.get('died', ''),
        'injured': request.POST.get('injured', ''),
        'evacuate': request.POST.get('evacuate', ''),
        'house': request.POST.get('house', ''),
        'province': request.POST.get('province', ''),
    }

    # ==========================================
    # 2. PROSES PREDIKSI ML
    # ==========================================

    if request.method == 'POST':

        try:
            if not model_path.exists():
                raise FileNotFoundError(
                    "File model disaster_classifier.joblib tidak ditemukan."
                )

            # Validasi provinsi
            province = prediction_values['province']

            if province not in ['Jawa Tengah', 'Jawa Timur']:
                raise ValueError("Pilih provinsi yang valid.")

            # Konversi input numerik
            numeric_fields = [
                'year',
                'amount',
                'died',
                'injured',
                'evacuate',
                'house',
            ]

            input_data = {}

            for field in numeric_fields:
                value = prediction_values[field]

                if value == '':
                    if field in ['year', 'amount']:
                        raise ValueError(
                            f"Kolom {field} wajib diisi."
                        )

                    input_data[field] = None

                else:
                    try:
                        number = int(value)
                    except (ValueError, TypeError):
                        raise ValueError(
                            f"Kolom {field} harus berupa angka bulat."
                        )

                    if number < 0:
                        raise ValueError(
                            f"Kolom {field} tidak boleh negatif."
                        )

                    input_data[field] = number

            # Validasi rentang tahun dataset
            if not 2002 <= input_data['year'] <= 2022:
                raise ValueError(
                    "Tahun harus berada dalam rentang 2002–2022."
                )

            input_data['province'] = province

            # Membuat DataFrame sesuai fitur training
            prediction_df = pd.DataFrame(
                [input_data],
                columns=[
                    'year',
                    'amount',
                    'died',
                    'injured',
                    'evacuate',
                    'house',
                    'province',
                ]
            )

            # Load model pipeline
            model = joblib.load(model_path)

            # Prediksi
            predicted_class = model.predict(prediction_df)[0]

            # Confidence score
            probabilities = model.predict_proba(prediction_df)[0]
            confidence = float(max(probabilities) * 100)

            prediction_result = {
                'disaster': predicted_class,
                'confidence': round(confidence, 2),
            }

        except (ValueError, FileNotFoundError) as error:
            prediction_error = str(error)

        except Exception:
            prediction_error = (
                "Terjadi kesalahan saat menjalankan model ML. "
                "Periksa file model dan konfigurasi Python."
            )

    # ==========================================
    # 3. ANALISIS RISIKO EXISTING
    # ==========================================

    risk_order = {
        'kritis': 1,
        'tinggi': 2,
        'sedang': 3,
        'rendah': 4,
    }

    reports.sort(
        key=lambda report: (
            risk_order.get(report.risk_level, 5),
            -report.id
        )
    )

    total_reports = len(reports)

    risk_summary = []

    for code, label in DisasterReport.RISK_CHOICES:

        count = sum(
            1 for report in reports
            if report.risk_level == code
        )

        percentage = (
            round(count / total_reports * 100)
            if total_reports > 0 else 0
        )

        risk_summary.append({
            'code': code,
            'label': label,
            'count': count,
            'percentage': percentage,
        })

    # ==========================================
    # 4. REKOMENDASI PENANGANAN
    # ==========================================

    recommendations = {
        'banjir': (
            'Pantau kenaikan debit air, siapkan jalur evakuasi, '
            'dan distribusikan bantuan ke wilayah terdampak.'
        ),
        'gempa': (
            'Periksa kondisi bangunan, hindari bangunan rusak, '
            'dan siapkan area evakuasi yang aman.'
        ),
        'tanah_longsor': (
            'Batasi akses ke area rawan longsor dan lakukan '
            'pemantauan kondisi lereng.'
        ),
        'kebakaran': (
            'Prioritaskan pemadaman, evakuasi warga, '
            'dan pengamanan area sekitar.'
        ),
        'tsunami': (
            'Prioritaskan evakuasi menuju tempat tinggi '
            'dan ikuti informasi resmi peringatan tsunami.'
        ),
        'angin_topan': (
            'Amankan area terbuka, hindari pohon atau bangunan '
            'yang berpotensi roboh, dan siapkan tempat berlindung.'
        ),
        'kekeringan': (
            'Pantau ketersediaan air bersih dan prioritaskan '
            'distribusi air untuk warga terdampak.'
        ),
        'lainnya': (
            'Lakukan verifikasi kondisi lapangan dan koordinasikan '
            'penanganan dengan petugas terkait.'
        ),
    }

    analyzed_reports = []

    for report in reports:
        recommendation = recommendations.get(
            report.disaster_type,
            recommendations['lainnya']
        )

        analyzed_reports.append({
            'report': report,
            'recommendation': recommendation,
        })

    high_risk_count = sum(
        1 for report in reports
        if report.risk_level in ['tinggi', 'kritis']
    )

    # ==========================================
    # 5. CONTEXT
    # ==========================================

    context = {
        'total_reports': total_reports,
        'high_risk_count': high_risk_count,
        'risk_summary': risk_summary,
        'analyzed_reports': analyzed_reports,
        'analysis_status': 'Active' if total_reports > 0 else 'Waiting',

        # ML Classification
        'prediction_result': prediction_result,
        'prediction_error': prediction_error,
        'prediction_values': prediction_values,
    }

    return render(request, 'ai_analysis.html', context)

def aid_management(request):
    return render(request, 'aid_management.html')


def volunteer_management(request):
    return render(request, 'volunteer_management.html')
