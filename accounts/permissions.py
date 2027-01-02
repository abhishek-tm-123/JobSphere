from rest_framework.permissions import BasePermission


class IsRecruiter(BasePermission):
    
    def has_permission(self, request, view):
        return request.user.role == "recruiter"
    
class IsJobPostOwner(BasePermission):
    
    def has_object_permission(self, request, view, obj):
        return obj.recruiter == request.user
    
    
class IsJobApplicationOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.applicant == request.user