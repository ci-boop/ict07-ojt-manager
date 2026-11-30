from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_redirect, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Role Dashboards
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('mentor/dashboard/', views.mentor_dashboard, name='mentor_dashboard'),

    # Student Async REST APIs
    path('api/student/clock/', views.api_student_clock, name='api_student_clock'),
    path('api/student/logs/', views.api_student_create_log, name='api_student_create_log'),
    path('api/student/logs/<int:log_id>/', views.api_student_delete_log, name='api_student_delete_log'),
    path('api/student/reports/upload/', views.api_student_upload_report, name='api_student_upload_report'),

    # Mentor Async REST APIs
    path('api/mentor/trainees/', views.api_mentor_trainees, name='api_mentor_trainees'),
    path('api/mentor/logs/<int:log_id>/review/', views.api_mentor_review_log, name='api_mentor_review_log'),
    path('api/mentor/reports/<int:report_id>/grade/', views.api_mentor_grade_report, name='api_mentor_grade_report'),

    # Shared Chart.js & Honors CSV/PDF Exports
    path('api/analytics/hours/', views.api_analytics_hours, name='api_analytics_hours'),
    path('api/reports/export/csv/', views.export_dtr_csv, name='export_dtr_csv'),
    path('api/reports/export/pdf/', views.export_dtr_pdf, name='export_dtr_pdf'),
]
