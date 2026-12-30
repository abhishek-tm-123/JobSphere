from django.shortcuts import render,get_object_or_404
from rest_framework.generics import CreateAPIView
from rest_framework import authentication,permissions

from application_management.serializers import JobApplicationSerializer

from job_management.models import Job
# Create your views here.


class JobApplicationCreateView(CreateAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = JobApplicationSerializer
    
    def perform_create(self, serializer):
        
        job_id = self.kwargs.get("job_id")
        
        job_instance = get_object_or_404(Job,id=job_id)
        
        serializer.save(applicant=self.request.user,job=job_instance)
