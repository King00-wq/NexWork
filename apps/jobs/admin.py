from django.contrib import admin
from .models import Job, Application, SavedJob


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "posted_by", "job_type", "is_active", "created_at")
    list_filter = ("job_type", "location_type", "is_active")
    search_fields = ("title", "description")


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("applicant", "job", "status", "applied_at")
    list_filter = ("status",)

admin.site.register(SavedJob)
