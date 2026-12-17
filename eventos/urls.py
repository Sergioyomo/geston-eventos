from django.urls import path
from . import views

urlpatterns = [

    path("", views.listaactividades, name="listaactividades"),
    path("buscar/", views.buscaractividad, name="buscaractividad"),
    path("eventos/nuevo/", views.nuevaactividad, name="nuevaactividad"),
    path('eventos/editar/<int:pk>', views.editaractividad, name='editaractividad'),
    path('eventos/eliminar/<int:pk>',views.eliminar_actividad, name='eliminaractividad' ),
    path('eventos/detalle/<int:pk>', views.detalleactividad, name='detalleactividad'),
    path('inscripcion/nuevo/', views.nuevainscripcion, name='nuevainscripcion'),

]