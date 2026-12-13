from django.urls import path

from sito import views

urlpatterns = [
    path("", views.home, name="home"),
]
