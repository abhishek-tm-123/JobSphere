from datetime import timezone

from rest_framework import serializers

from application_management.models import JobApplication

class JobApplicationSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = JobApplication
        fields = "__all__"
        read_only_fields = ["id","job","applicant","status","applied_at","updated_at"]
        
    def validate(self, attrs):
        user = self.context["request"].user
        
        profile_resume = user.jobseeker_profile.resume
        application_resume = attrs.get("resume")
        
        if not profile_resume and not application_resume:
            raise serializers.ValidationError({
                "resume":"Please upload a resume to apply for this job ."
            })
            
        job = attrs.get("job")
        
        if job.application_deadline > timezone.now().date():
            raise serializers.ValidationError({
                {"job": "Application deadline has passed. You cannot apply for this job."}
            })
        return attrs
    
    def create(self, validated_data):
        user = self.context["request"].user
        
        if not validated_data.get("resume"):
            validated_data["resume"] = user.jobseeker_profile.resume
        
        return super().create(validated_data)    
    
    
class JobApplicationReviewSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = JobApplication
        fields = "__all__"
        read_only_fields = ["id","job","applicant","resume","cover_letter","applied_at","updated_at"]