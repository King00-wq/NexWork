from django import forms
from .models import Profile, CompanyProfile, PortfolioProject


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("avatar", "bio", "location", "website", "github", "linkedin",
                  "resume", "experience_years", "hourly_rate", "skills")
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 4, "class": "nw-input"}),
            "skills": forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name not in ("skills",):
                field.widget.attrs.setdefault("class", "nw-input")


class CompanyProfileForm(forms.ModelForm):
    class Meta:
        model = CompanyProfile
        fields = ("company_name", "industry", "company_size", "logo", "description", "founded_year", "website")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "nw-input")


class PortfolioProjectForm(forms.ModelForm):
    class Meta:
        model = PortfolioProject
        fields = ("title", "description", "image", "url", "github_url", "tech_stack")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "nw-input")
