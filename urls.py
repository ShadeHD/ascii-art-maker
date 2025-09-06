
from django.urls import path
from . import views

urlpatterns = [
    path('', views.generate_ascii_art, name='generate_ascii_art'),
]
