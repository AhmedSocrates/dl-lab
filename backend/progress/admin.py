from django.contrib import admin
from .models import UserConceptProgress, PathEnrollment

@admin.register(UserConceptProgress)
class UserConceptProgressAdmin(admin.ModelAdmin):
    list_display = ["user", "concept", "status", "mastered_at"]
    list_filter = ["status"]

@admin.register(PathEnrollment)
class PathEnrollmentAdmin(admin.ModelAdmin):
    list_display = ["user", "path", "enrolled_at"]
    
