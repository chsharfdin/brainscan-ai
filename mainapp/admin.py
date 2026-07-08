from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, ScanResult, MedicalReport


class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_approved', 'is_active', 'created_at')
    list_filter = ('role', 'is_approved', 'is_active', 'gender', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone')
    ordering = ('-created_at',)

    fieldsets = UserAdmin.fieldsets + (
        ('Role & Status', {
            'fields': ('role', 'is_approved', 'phone', 'address', 'date_of_birth', 'gender', 'profile_picture')
        }),
        ('Doctor Info', {
            'fields': ('specialization', 'license_number', 'hospital_name', 'years_of_experience'),
            'classes': ('collapse',),
        }),
        ('Patient Info', {
            'fields': ('blood_group', 'emergency_contact', 'medical_history'),
            'classes': ('collapse',),
        }),
    )

    actions = ['approve_doctors', 'reject_doctors']

    def approve_doctors(self, request, queryset):
        queryset.filter(role='doctor').update(is_approved=True)

    approve_doctors.short_description = "Approve selected doctors"

    def reject_doctors(self, request, queryset):
        queryset.filter(role='doctor').update(is_approved=False)

    reject_doctors.short_description = "Reject selected doctors"


admin.site.register(User, CustomUserAdmin)


@admin.register(ScanResult)
class ScanResultAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'result', 'tumor_type', 'confidence_score', 'severity', 'scan_date', 'reviewed_by')
    list_filter = ('result', 'tumor_type', 'severity', 'scan_date')
    search_fields = ('patient__username', 'patient__email', 'doctor_notes')
    date_hierarchy = 'scan_date'


@admin.register(MedicalReport)
class MedicalReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'scan', 'generated_by', 'created_at')
    search_fields = ('scan__patient__username', 'report_content')

