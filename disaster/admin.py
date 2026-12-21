from django.contrib import admin
from .models import DisasterReport


@admin.register(DisasterReport)
class DisasterReportAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'disaster_type',
        'location',
        'risk_level',
        'status',
        'reported_at',
    )

    list_filter = (
        'disaster_type',
        'risk_level',
        'status',
    )

    search_fields = (
        'title',
        'location',
        'description',
    )