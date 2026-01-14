from django.contrib import admin
from .models import Concert, ConcertAttending

# Register Concert model to manage concerts in admin
admin.site.register(Concert)

# Register ConcertAttending to manage attendance in admin
admin.site.register(ConcertAttending)
