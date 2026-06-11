from django.contrib import admin
from .models import Profile, CompanyProfile, PortfolioProject, Skill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category")
    search_fields = ("name",)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "location", "experience_years")
    raw_id_fields = ("user",)


admin.site.register(CompanyProfile)
admin.site.register(PortfolioProject)
