from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
    )
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='patient')
    is_approved = models.BooleanField(default=False)
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Doctor fields
    specialization = models.CharField(max_length=100, blank=True, null=True)
    license_number = models.CharField(max_length=50, blank=True, null=True)
    hospital_name = models.CharField(max_length=100, blank=True, null=True)
    years_of_experience = models.PositiveIntegerField(blank=True, null=True)

    # Patient fields
    blood_group = models.CharField(max_length=5, blank=True, null=True)
    emergency_contact = models.CharField(max_length=15, blank=True, null=True)
    medical_history = models.TextField(blank=True, null=True)

    def is_patient(self):
        return self.role == 'patient'

    def is_doctor(self):
        return self.role == 'doctor'

    def is_admin_user(self):
        return self.role == 'admin'

    def get_role_display(self):
        return dict(self.ROLE_CHOICES).get(self.role, self.role)

    class Meta:
        db_table = 'auth_user'


class ScanResult(models.Model):
    RESULT_CHOICES = (
        ('positive', 'Positive'),
        ('negative', 'Negative'),
        ('pending', 'Pending'),
    )
    TUMOR_TYPE_CHOICES = (
        ('none', 'None'),
        ('glioma', 'Glioma'),
        ('meningioma', 'Meningioma'),
        ('pituitary', 'Pituitary'),
        ('other', 'Other'),
    )
    SEVERITY_CHOICES = (
        ('none', 'None'),
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    )

    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='scans')
    scan_image = models.ImageField(upload_to='scans/')
    result = models.CharField(max_length=10, choices=RESULT_CHOICES, default='pending')
    tumor_type = models.CharField(max_length=20, choices=TUMOR_TYPE_CHOICES, default='none')
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='none')
    confidence_score = models.FloatField(default=0.0)
    processing_time = models.FloatField(default=0.0)
    model_used = models.CharField(max_length=50, default='CNN-v2.0')
    scan_date = models.DateTimeField(auto_now_add=True)

    reviewed_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='reviewed_scans', limit_choices_to={'role': 'doctor'}
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    doctor_notes = models.TextField(blank=True, null=True)
    doctor_diagnosis = models.TextField(blank=True, null=True)

    def get_result_display(self):
        return dict(self.RESULT_CHOICES).get(self.result, self.result)

    def get_tumor_type_display(self):
        return dict(self.TUMOR_TYPE_CHOICES).get(self.tumor_type, self.tumor_type)

    def get_severity_display(self):
        return dict(self.SEVERITY_CHOICES).get(self.severity, self.severity)

    def get_confidence_display(self):
        return f"{self.confidence_score:.1f}%"

    def __str__(self):
        return f"Scan #{self.id} - {self.patient.username}"


class MedicalReport(models.Model):
    scan = models.OneToOneField(ScanResult, on_delete=models.CASCADE, related_name='report')
    generated_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True,
        related_name='generated_reports', limit_choices_to={'role': 'doctor'}
    )
    report_content = models.TextField()
    recommendations = models.TextField(blank=True, null=True)
    follow_up_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Report for Scan #{self.scan.id}"