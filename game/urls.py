from django.urls import path

from . import views

urlpatterns = [
    path("", views.meja, name="meja"),
    path("baru/", views.game_baru, name="game_baru"),
    path("main/", views.main_kartu, name="main_kartu"),
    path("pass/", views.pass_giliran, name="pass_giliran"),
]
