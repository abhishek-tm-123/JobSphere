"""
URL configuration for JobSphere project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from accounts.views import RecruiterSignupView,RecruiterProfileRetrieveUpdateView,JobSeekerSignUpView,JobSeekerProfileRetriveUpdateView

from job_management.views import JobCreateView,JobListView,JobRetrieveView,JobUpdateDeleteView

from application_management.views import JobApplicationCreateView,JobApplicationReviewView,JobApplicationRetrieveView,JobApplicationListView

from rest_framework.authtoken.views import ObtainAuthToken

urlpatterns = [
    path('admin/', admin.site.urls),
    #accounts - Recruiter
    path('recruiter/signup/',RecruiterSignupView.as_view()),
    path('recruiter/profile/',RecruiterProfileRetrieveUpdateView.as_view()),
    #token
    path('token/',ObtainAuthToken.as_view()),
    #job
    path('jobs/create/', JobCreateView.as_view()),
    path('jobs/', JobListView.as_view()),
    path('jobs/<int:pk>/', JobRetrieveView.as_view()),
    path('jobs/<int:pk>/manage/', JobUpdateDeleteView.as_view()),
    #accounts - Jobseeker
    path('jobseeker/signup/',JobSeekerSignUpView.as_view()),
    path('jobseeker/profile/',JobSeekerProfileRetriveUpdateView.as_view()),
    #application
    path('job/<int:job_id>/apply/',JobApplicationCreateView.as_view()),
    path('applications/',JobApplicationListView.as_view()),
    path('application/<int:pk>/review/',JobApplicationReviewView.as_view()),
    path('application/<int:pk>/',JobApplicationRetrieveView.as_view()),
    
    
]
