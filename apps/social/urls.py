from django.urls import path
from . import views

app_name = "social"

urlpatterns = [
    path("", views.feed, name="feed"),
    path("post/", views.create_post, name="create_post"),
    path("post/<uuid:pk>/like/", views.toggle_like, name="like"),
    path("post/<uuid:pk>/comment/", views.add_comment, name="comment"),
]
