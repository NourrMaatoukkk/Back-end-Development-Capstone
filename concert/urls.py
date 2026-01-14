from django.urls import path, re_path
from . import views

urlpatterns = [
    # Home page
    re_path(r"^$", views.index, name="index"),

    # Songs page
    path("songs/", views.songs, name="songs"),

    # Photos page
    path("photos/", views.photos, name="photos"),

    # Authentication
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("signup/", views.signup, name="signup"),

    # Concerts
    path("concert/", views.concerts, name="concerts"),
    path("concert-detail/<int:id>/", views.concert_detail, name="concert_detail"),
    path("concert_attendee/", views.concert_attendee, name="concert_attendee"),
]
