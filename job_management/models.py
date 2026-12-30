from django.db import models

# Create your models here.

from accounts.models import User


class Job(models.Model):

    JOB_TYPE_CHOICES = [
        ("full_time", "Full Time"),
        ("part_time", "Part Time"),
        ("internship", "Internship"),
        ("contract", "Contract"),
    ]

    EXPERIENCE_CHOICES = [
        ("fresher", "Fresher"),
        ("0-1", "0-1 Years"),
        ("1-3", "1-3 Years"),
        ("3-5", "3-5 Years"),
        ("5+", "5+ Years"),
    ]

    STATUS_CHOICES = [
        ("active", "Active"),
        ("closed", "Closed"),
    ]

    recruiter = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posted_jobs"
    )

    title = models.CharField(max_length=200)
    description = models.TextField()

    required_skills = models.JSONField(default=list)

    qualification = models.CharField(max_length=255)

    experience = models.CharField(
        max_length=20,
        choices=EXPERIENCE_CHOICES
    )

    job_type = models.CharField(
        max_length=20,
        choices=JOB_TYPE_CHOICES
    )

    location = models.CharField(max_length=255)

    salary_min = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    salary_max = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    application_deadline = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title