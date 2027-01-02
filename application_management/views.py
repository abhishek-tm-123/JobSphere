from django.shortcuts import render,get_object_or_404
from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView,ListAPIView
from rest_framework import authentication,permissions

from application_management.serializers import JobApplicationSerializer,JobApplicationReviewSerializer

from job_management.models import Job

from application_management.models import JobApplication

from accounts.permissions import IsJobApplicationOwner,IsRecruiter
# Create your views here.


class JobApplicationCreateView(CreateAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = JobApplicationSerializer
    
    def perform_create(self, serializer):
        
        job_id = self.kwargs.get("job_id")
        
        job_instance = get_object_or_404(Job,id=job_id)
        
        serializer.save(applicant=self.request.user,job=job_instance)
        
class JobApplicationRetrieveView(RetrieveAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [IsJobApplicationOwner]
    
    serializer_class = JobApplicationSerializer
    
    def get_queryset(self):
        return JobApplication.objects.filter(applicant=self.request.user)
    

class JobApplicationListView(ListAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = JobApplicationSerializer
    
    def get_queryset(self):
        return JobApplication.objects.filter(applicant=self.request.user)


class JobApplicationReviewView(UpdateAPIView,RetrieveAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsRecruiter]
    serializer_class = JobApplicationReviewSerializer
    
    def get_queryset(self):
        return JobApplication.objects.filter(job__recruiter=self.request.user)