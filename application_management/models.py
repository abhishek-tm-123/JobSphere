from django.db import models
from accounts.models import User
from job_management.models import Job

from django.db.models.signals import post_save

from django.core.mail import send_mail

from JobSphere import settings

class JobApplication(models.Model):

    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("under_review", "Under Review"),
        ("shortlisted", "Shortlisted"),
        ("rejected", "Rejected"),
        ("selected", "Selected"),
    ]

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    applicant = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    resume = models.FileField(
        upload_to="applications/resumes/",
        blank=True,
        null=True
    )

    cover_letter = models.TextField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-applied_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["job", "applicant"],
                name="unique_job_application"
            )
        ]

    def __str__(self):
        return f"{self.applicant} - {self.job}"
    
    
def sent_application_status(sender,instance,created,**kwargs):
    
    if created :
        return
    
    if instance.status in ["rejected","selected"]:
        send_mail(
            subject="Application Status Update",
            message=f"Your application status is now {instance.status}.",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[instance.applicant.email],
            fail_silently=False
        )
        
post_save.connect(sent_application_status,sender=JobApplication)