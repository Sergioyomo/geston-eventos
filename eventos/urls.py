from django.urls import path
from . import views

urlpatterns = [

    path("", views.listaeventos, name="listaeventos"),
    path("nuevo/", views.nuevoevento, name="nuevoevento"),
]