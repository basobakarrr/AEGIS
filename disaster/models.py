
from django.db import models


class DisasterReport(models.Model):

    DISASTER_CHOICES = [
        ('banjir', 'Banjir'),
        ('gempa', 'Gempa Bumi'),
        ('tanah_longsor', 'Tanah Longsor'),
        ('kebakaran', 'Kebakaran'),
        ('tsunami', 'Tsunami'),
        ('angin_topan', 'Angin Topan'),
        ('kekeringan', 'Kekeringan'),
        ('lainnya', 'Lainnya'),
    ]

    RISK_CHOICES = [
        ('rendah', 'Rendah'),
        ('sedang', 'Sedang'),
        ('tinggi', 'Tinggi'),
        ('kritis', 'Kritis'),
    ]

    STATUS_CHOICES = [
        ('menunggu', 'Menunggu'),
        ('diverifikasi', 'Diverifikasi'),
        ('diproses', 'Diproses'),
        ('selesai', 'Selesai'),
    ]

    fatalities = models.PositiveIntegerField(default=0)
    injured = models.PositiveIntegerField(default=0)
    evacuated = models.PositiveIntegerField(default=0)
    houses_damaged = models.PositiveIntegerField(default=0)

    title = models.CharField(max_length=200)
    disaster_type = models.CharField(
        max_length=30,
        choices=DISASTER_CHOICES
    )
    description = models.TextField()
    location = models.CharField(max_length=255)

    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    risk_level = models.CharField(
        max_length=20,
        choices=RISK_CHOICES,
        default='sedang'
    )

    risk_score = models.FloatField(null=True, blank=True)

    suggested_risk_level = models.CharField(
        max_length=20,
        choices=RISK_CHOICES,
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='menunggu'
    )

    reported_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title