from django import forms
from .models import Job, Application


class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ("title", "job_type", "location_type", "location", "salary_range",
                  "description", "requirements", "skills_required", "deadline", "is_active")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 6}),
            "requirements": forms.Textarea(attrs={"rows": 4}),
            "skills_required": forms.CheckboxSelectMultiple(),
            "deadline": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != "skills_required":
                field.widget.attrs.setdefault("class", "nw-input")


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ("cover_letter",)
        widgets = {
            "cover_letter": forms.Textarea(attrs={"rows": 5, "class": "nw-input",
                                                   "placeholder": "Tell the client why you're a great fit..."}),
        }
