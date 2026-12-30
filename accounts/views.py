from django.shortcuts import render

from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView
from rest_framework import authentication,permissions

from accounts.serializers import RecruiterSerializer,RecruiterProfileSerializer,JobSeekerSerializer,JobSeekerProfileSerializer
from accounts.models import RecruiterProfile,JobSeekerProfile


# Create your views here.


class RecruiterSignupView(CreateAPIView):
    
    serializer_class = RecruiterSerializer
    
    
class RecruiterProfileRetrieveUpdateView(RetrieveAPIView,UpdateAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = RecruiterProfileSerializer
    
    def get_object(self):
        return RecruiterProfile.objects.get(user=self.request.user)
    
class JobSeekerSignUpView(CreateAPIView):
    serializer_class = JobSeekerSerializer
    
class JobSeekerProfileRetriveUpdateView(RetrieveAPIView,UpdateAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = JobSeekerProfileSerializer
    
    def get_object(self):
        return JobSeekerProfile.objects.get(user=self.request.user)
