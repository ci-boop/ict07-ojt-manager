from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'STUDENT', 'Student Trainee'
        MENTOR = 'MENTOR', 'Faculty Advisor / Industry Mentor'

    email = models.EmailField(unique=True)
    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.STUDENT,
        db_index=True,
    )

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.role})"


class InternProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='intern_profile',
    )
    mentor = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='assigned_interns',
        limit_choices_to={'role': User.Role.MENTOR},
        db_index=True,
    )
    student_id_number = models.CharField(max_length=32, unique=True)
    company_name = models.CharField(max_length=150)
    department = models.CharField(max_length=100)
    required_hours = models.DecimalField(max_digits=6, decimal_places=2, default=260.00)
    start_date = models.DateField()

    class Meta:
        db_table = 'intern_profiles'

    def __str__(self):
        return f"{self.student_id_number} - {self.user.get_full_name()}"


class DailyLog(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending Review'
        APPROVED = 'APPROVED', 'Approved'
        REJECTED = 'REJECTED', 'Rejected'

    intern = models.ForeignKey(
        InternProfile,
        on_delete=models.CASCADE,
        related_name='daily_logs',
        db_index=True,
    )
    log_date = models.DateField(db_index=True)
    time_in = models.TimeField()
    time_out = models.TimeField(null=True, blank=True)
    rendered_hours = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    task_description = models.TextField()
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    mentor_remarks = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'daily_logs'
        ordering = ['-log_date', '-time_in']
        indexes = [
            models.Index(fields=['intern', 'status']),
        ]

    def __str__(self):
        return f"{self.intern.student_id_number} | {self.log_date} ({self.status})"


class WeeklyReport(models.Model):
    intern = models.ForeignKey(
        InternProfile,
        on_delete=models.CASCADE,
        related_name='weekly_reports',
        db_index=True,
    )
    week_number = models.PositiveIntegerField()
    pdf_file = models.FileField(upload_to='weekly_reports/%Y/%m/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    milestone_grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    feedback = models.TextField(blank=True)

    class Meta:
        db_table = 'weekly_reports'
        ordering = ['week_number']
        constraints = [
            models.UniqueConstraint(
                fields=['intern', 'week_number'],
                name='unique_intern_week_report',
            )
        ]

    def __str__(self):
        return f"{self.intern.student_id_number} - Week {self.week_number}"


class SecurityAuditLog(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs',
    )
    ip_address = models.GenericIPAddressField()
    action = models.CharField(max_length=255)
    endpoint = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        db_table = 'security_audit_logs'
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.created_at}] {self.ip_address} - {self.action}"