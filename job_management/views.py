from django.shortcuts import render

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions

from job_management.serializers import JobSerializer
from job_management.models import Job

from accounts.permissions import IsRecruiter,IsJobPostOwner

# Create your views here.


class JobCreateView(CreateAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [IsRecruiter]
    
    serializer_class = JobSerializer
    
    def perform_create(self, serializer):
        
        serializer.save(recruiter=self.request.user)
        
class JobListView(ListAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = JobSerializer
    
    queryset = Job.objects.all()
    
class JobRetrieveView(RetrieveAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = JobSerializer
    
    queryset = Job.objects.all()
    
    
class JobUpdateDeleteView(UpdateAPIView,DestroyAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [IsJobPostOwner]
    
    serializer_class = JobSerializer
    
    queryset = Job.objects.all()
    