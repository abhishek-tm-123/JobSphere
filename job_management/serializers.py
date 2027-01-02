from rest_framework import serializers

from job_management.models import Job

from application_management.models import JobApplication

from application_management.serializers import JobApplicationSerializer
class JobSerializer(serializers.ModelSerializer):
    
    recruiter = serializers.StringRelatedField()
    
    application_count = serializers.SerializerMethodField()
    
    applications = serializers.SerializerMethodField()

    class Meta:
        
        model = Job
        
        fields = "__all__"
        
        read_only_fields = ["id","recruiter","created_at","updated_at"]
        
    
    def get_application_count(self,obj):
        
        user = self.context["request"].user
        
        if obj.recruiter == user:
            return obj.applications.count()
        
        return None
    
    def get_applications(self,obj):
        
        user = self.context["request"].user
        
        if obj.recruiter == user:
            
            qs = JobApplication.objects.filter(job=obj)
            
            serializer_instance = JobApplicationSerializer(qs,many=True)
            
            return serializer_instance.data
        
        return None