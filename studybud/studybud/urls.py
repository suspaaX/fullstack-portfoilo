from django.contrib import admin
from django.urls import path
from django.http import HttpResponse


def Home(request):
    return HttpResponse('Homepage')

def Room(request):
    return HttpResponse('Room')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/'),
    path('room/'),

]
