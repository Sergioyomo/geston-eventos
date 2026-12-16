from django.urls import path
from . import views

urlpatterns = [

    path("", views.listaactividades, name="listaactividades"),
    path("buscar/", views.buscaractividad, name="buscaractividad"),
]