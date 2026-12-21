from django import forms
from .models import DisasterReport


class DisasterReportForm(forms.ModelForm):
    class Meta:
        model = DisasterReport

        fields = [
            'title',
            'disaster_type',
            'description',
            'location',
            'latitude',
            'longitude',
            'risk_level',
            'fatalities',
            'injured',
            'evacuated',
            'houses_damaged',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan judul laporan'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Jelaskan kondisi bencana'
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Masukkan lokasi bencana'
            }),

            'latitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': 'any',
                'placeholder': 'Contoh: -7.5666'
            }),

            'longitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': 'any',
                'placeholder': 'Contoh: 110.8167'
            }),

            'fatalities': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'placeholder': 'Jumlah korban meninggal'
            }),

            'injured': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'placeholder': 'Jumlah korban luka-luka'
            }),

            'evacuated': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'placeholder': 'Jumlah pengungsi'
            }),

            'houses_damaged': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'placeholder': 'Jumlah rumah rusak'
            }),
        }
