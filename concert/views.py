from datetime import datetime
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.contrib.auth.hashers import make_password

from concert.forms import LoginForm, SignUpForm
from concert.models import Concert, ConcertAttending

# ----------------------------
# User signup
# ----------------------------
def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = User.objects.filter(username=username).first()
        if user:
            return render(request, "signup.html", {"form": SignUpForm, "message": "user already exist"})
        else:
            user = User.objects.create(username=username, password=make_password(password))
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
    return render(request, "signup.html", {"form": SignUpForm})

# ----------------------------
# Home page
# ----------------------------
def index(request):
    return render(request, "index.html")

# ----------------------------
# Songs page
# ----------------------------
def songs(request):
    songs = [
        {
            "id": 1,
            "title": "duis faucibus accumsan odio curabitur convallis",
            "lyrics": "Morbi non lectus. Aliquam sit amet diam in magna bibendum imperdiet. Nullam orci pede, venenatis non, sodales sed, tincidunt eu, felis."
        }
    ]
    return render(request, "songs.html", {"songs": songs})

# ----------------------------
# Photos page
# ----------------------------
def photos(request):
    photos = [
        {
            "id": 1,
            "pic_url": "https://via.placeholder.com/600x400.png?text=Concert+Photo",
            "event_country": "USA",
            "event_state": "CA",
            "event_city": "Los Angeles",
            "event_date": datetime.now().strftime("%Y-%m-%d")
        },
        {
            "id": 2,
            "pic_url": "https://via.placeholder.com/600x400.png?text=Live+Show",
            "event_country": "USA",
            "event_state": "NY",
            "event_city": "New York",
            "event_date": datetime.now().strftime("%Y-%m-%d")
        }
    ]
    return render(request, "photos.html", {"photos": photos})

# ----------------------------
# Login view
# ----------------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        try:
            user = User.objects.get(username=username)
            if user.check_password(password):
                login(request, user)
                return HttpResponseRedirect(reverse("index"))
        except User.DoesNotExist:
            return render(request, "login.html", {"form": LoginForm})
    return render(request, "login.html", {"form": LoginForm})

# ----------------------------
# Logout view
# ----------------------------
def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("login"))

# ----------------------------
# Concerts list page
# ----------------------------
def concerts(request):
    if request.user.is_authenticated:
        lst_of_concert = []
        concert_objects = Concert.objects.all()
        for item in concert_objects:
            try:
                status = item.attendee.filter(user=request.user).first().attending
            except:
                status = "-"
            lst_of_concert.append({
                "concert": item,
                "status": status
            })
        return render(request, "concerts.html", {"concerts": lst_of_concert})
    else:
        return HttpResponseRedirect(reverse("login"))

# ----------------------------
# Concert detail page
# ----------------------------
def concert_detail(request, id):
    if request.user.is_authenticated:
        obj = Concert.objects.get(pk=id)
        try:
            status = obj.attendee.filter(user=request.user).first().attending
        except:
            status = "-"
        return render(
            request,
            "concert_detail.html",
            {
                "concert_details": obj,
                "status": status,
                "attending_choices": ConcertAttending.AttendingChoices.choices
            }
        )
    else:
        return HttpResponseRedirect(reverse("login"))

# ----------------------------
# Concert attendance handler
# ----------------------------
def concert_attendee(request):
    if request.user.is_authenticated and request.method == "POST":
        concert_id = request.POST.get("concert_id")
        attendee_status = request.POST.get("attendee_choice")
        obj = ConcertAttending.objects.filter(concert_id=concert_id, user=request.user).first()
        if obj:
            obj.attending = attendee_status
            obj.save()
        else:
            ConcertAttending.objects.create(
                concert_id=concert_id,
                user=request.user,
                attending=attendee_status
            )
    return HttpResponseRedirect(reverse("concerts"))
