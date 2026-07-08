from django.urls import path
from . import views

urlpatterns = [
    # Public pages
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Registration
    path('register/', views.register_choice_view, name='register_choice'),
    path('register/patient/', views.register_patient_view, name='register_patient'),
    path('register/doctor/', views.register_doctor_view, name='register_doctor'),

    # Dashboards
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('patient/dashboard/', views.patient_dashboard_view, name='patient_dashboard'),
    path('doctor/dashboard/', views.doctor_dashboard_view, name='doctor_dashboard'),
    path('admin/dashboard/', views.admin_dashboard_view, name='admin_dashboard'),

    # Profile
    path('profile/', views.profile_view, name='profile'),
    path('profile/update/', views.profile_update_view, name='profile_update'),

    # Admin management
    path('admin/users/', views.manage_users_view, name='manage_users'),
    path('admin/doctors/pending/', views.pending_doctors_view, name='pending_doctors'),
    path('admin/doctor/approve/<int:user_id>/', views.approve_doctor_view, name='approve_doctor'),
    path('admin/user/delete/<int:user_id>/', views.delete_user_view, name='delete_user'),

    # Detection
    path('upload/', views.upload_scan_view, name='upload_scan'),
    path('result/<int:scan_id>/', views.scan_result_view, name='scan_result'),
    path('history/', views.scan_history_view, name='scan_history'),
    path('all-scans/', views.all_scans_view, name='all_scans'),
    path('scan-detail/<int:scan_id>/', views.scan_detail_view, name='scan_detail'),
    path('report/create/<int:scan_id>/', views.create_report_view, name='create_report'),
    path('report/edit/<int:scan_id>/', views.edit_report_view, name='edit_report'),
    path('scan/delete/<int:scan_id>/', views.delete_scan_view, name='delete_scan'),
]
