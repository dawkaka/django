
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("placeholder", views.placeholder_request, name="placeholder_request"),
    path("profile", views.profile, name="profile"),
    path("posts", views.list_posts, name="list_posts"),
    path("posts/create", views.create_post, name="create_post"),
]
