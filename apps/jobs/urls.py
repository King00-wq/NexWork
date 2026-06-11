from django.urls import path
from . import views

app_name = "jobs"

urlpatterns = [
    path("", views.JobListView.as_view(), name="list"),
    path("post/", views.JobCreateView.as_view(), name="create"),
    path("<uuid:pk>/", views.JobDetailView.as_view(), name="detail"),
    path("<uuid:pk>/edit/", views.JobUpdateView.as_view(), name="edit"),
    path("<uuid:pk>/delete/", views.JobDeleteView.as_view(), name="delete"),
    path("<uuid:pk>/apply/", views.apply_to_job, name="apply"),
    path("<uuid:pk>/save/", views.toggle_save_job, name="save"),
    path("applications/<uuid:pk>/status/", views.update_application_status, name="update_status"),
]
