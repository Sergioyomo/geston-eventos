from django.shortcuts import render
from .models import *

# Create your views here.

def listaeventos(request): 
    eventos = Evento.objects.all().order_by('nombre')
    context = {'eventos': eventos}
    
     # Dentro de esta vista capturamos el evento de Filtro de lista_eventos.html
    nombre = request.GET.get("nombre", "")
    if nombre:
        eventos = eventos.filter(nombre__icontains=nombre)
    else:
        eventos = Evento.objects.all().order_by('nombre')

    context = {'eventos': eventos, 'nombre': nombre}
    return render(request, 'eventos/lista_eventos.html', context)

def nuevoevento(request):
    # Si el método es POST, significa que se ha enviado el formulario
    if request.method == "POST":
        nombre = request.POST.get("nombre", "")
        direccion = request.POST.get("direccion", "")
        aforo = request.POST.get("aforo", "")
        # Para comprobar en terminal
        print(f"\b--------\bNombre: {nombre}, Dirección: {direccion}, Aforo: {aforo}\b--------\b")
        
        
        evento = Evento(nombre=nombre, direccion=direccion, aforo=aforo)
        evento.save()
    return render(request, 'eventos/nuevo_evento.html')