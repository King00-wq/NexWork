from django.urls import path
from . import views

app_name = "profiles"

urlpatterns = [
    path("edit/", views.edit_profile, name="edit"),
    path("company/", views.edit_company, name="edit_company"),
    path("portfolio/add/", views.add_portfolio_project, name="add_portfolio"),
    path("portfolio/<uuid:pk>/delete/", views.delete_portfolio_project, name="delete_portfolio"),
    path("<str:username>/", views.PublicProfileView.as_view(), name="public"),
]
