from rest_framework import serializers

from accounts.models import User,RecruiterProfile,JobSeekerProfile

class RecruiterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email","password","phone","role"]
        read_only_fields = ["id","role"]
        
    def create(self, validated_data):
        return User.objects.create_user(**validated_data,role="recruiter")
    
        
class RecruiterProfileSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = RecruiterProfile
        fields = "__all__"
        read_only_fields = ["id","user","created_at","updated_at"]
        
class JobSeekerSerializer(RecruiterSerializer):
    
    def create(self, validated_data):
        return User.objects.create_user(**validated_data,role="job_seeker")
    
class JobSeekerProfileSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = JobSeekerProfile
        fields = "__all__"
        read_only_fields = ["id","user","created_at","updated_at"]