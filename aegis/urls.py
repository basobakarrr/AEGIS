from django.contrib import admin
from django.urls import path
from disaster import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Disaster Reports
    path('reports/', views.disaster_reports, name='disaster_reports'),
    path(
        'reports/update-status/<int:report_id>/',
        views.update_report_status,
        name='update_report_status'
    ),

    # AEGIS Services
    path('map/', views.disaster_map, name='disaster_map'),
    path('ai-analysis/', views.ai_analysis, name='ai_analysis'),
    path('aid/', views.aid_management, name='aid_management'),
    path('volunteers/', views.volunteer_management, name='volunteer_management'),
]