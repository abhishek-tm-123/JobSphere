from django.db import models

from django.contrib.auth.models import AbstractUser

from django.db.models.signals import post_save

from django.core.mail import send_mail

from JobSphere import settings
# Create your models here.


class User(AbstractUser):
    phone = models.CharField(max_length=15)
    ROLE_CHOICES = (
        ("Recruiter","recruiter"),
        ("Job_seeker","job_seeker")
    )
    
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default="job_seeker")
    
    
    
class JobSeekerProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="jobseeker_profile"
    )

    bio = models.TextField(blank=True, null=True)

    location = models.CharField(max_length=200, blank=True)

    education = models.CharField(max_length=200, blank=True)

    skills = models.TextField(blank=True)

    experience_years = models.PositiveIntegerField(default=0)

    resume = models.FileField(
        upload_to="resumes/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"JobSeekerProfile: {self.user.username}"
    
    

class RecruiterProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="recruiter_profile"
    )

    bio = models.TextField(blank=True, null=True)

    designation = models.CharField(max_length=100, blank=True)

    company_name = models.CharField(max_length=200,blank=True)

    company_website = models.URLField(blank=True)

    location = models.CharField(max_length=200, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"RecruiterProfile: {self.user.username}"    
    
    
def create_recruiter_profile(sender,instance,created,**kwargs):
    if created and instance.role == "recruiter":
        RecruiterProfile.objects.create(user=instance)
        
post_save.connect(create_recruiter_profile,sender=User)


def create_jobseeker_profile(sender,instance,created,**kwargs):
    if created and instance.role == "job_seeker":
        JobSeekerProfile.objects.create(user=instance)
        
post_save.connect(create_jobseeker_profile,sender=User)

from django.core.mail import send_mail
from django.conf import settings

def send_invitation_mail(sender, instance, created, **kwargs):
    if created and instance.role == "recruiter":
        send_mail(
            subject="Welcome to JobSphere!",
            message=f"""
Hello {instance.username},

Welcome to JobSphere!

Your recruiter account has been successfully created.

You can now start using our platform to:

- Create and manage your company profile.
- Publish job vacancies.
- View and manage job applications.
- Analyse candidate resumes using AI-powered insights.
- Identify suitable candidates for your job openings.

We are excited to help you find the right talent for your organization.

Thank you for joining us!

Best Regards,
JobSphere Team
            """,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[instance.email],
            fail_silently=False,
        )
        
    if created and instance.role == "job_seeker":
        send_mail(
            subject="Welcome to JobSphere!",
            message=
f"""
Hello {instance.username},

Welcome to JobSphere!

Your job seeker account has been successfully created.

You can now start using our platform to:

- Create and manage your professional profile.
- Upload and update your resume.
- Explore and search for relevant job opportunities.
- Receive AI-powered job recommendations based on your skills and profile.
- Apply for jobs that match your qualifications.
- Track your application status and progress.

We are excited to help you discover new career opportunities and take the next step in your professional journey.

Thank you for joining us!

Best Regards,
JobSphere Team
""",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[instance.email],
            fail_silently=False,
        )

post_save.connect(send_invitation_mail,User)


