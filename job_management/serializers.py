from rest_framework import serializers

from job_management.models import Job

class JobSerializer(serializers.ModelSerializer):
    
    recruiter = serializers.StringRelatedField()
    
    class Meta:
        
        model = Job
        
        fields = "__all__"
        
        read_only_fields = ["id","recruiter","created_at","updated_at"]