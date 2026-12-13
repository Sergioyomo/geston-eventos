from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import ContactoForm, EventoForm
from django.contrib import messages
from django.utils import timezone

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
        
    mensaje = request.session.pop("mensaje", "")
    context = {
        "eventos": eventos,
        "nombre": nombre,
        "mensaje": mensaje,
    }
    return render(request, "eventos/lista_eventos.html", context)

def detalleevento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    formulario = EventoForm(instance=evento)
    return render(request, "eventos/evento_form.html", {"formulario": formulario,'action': 'detail'})

def nuevoevento(request):
    if request.method == "POST":
        formulario = EventoForm(request.POST) # Para POST, formulario con datos
        
        # Métodos recomendado para validar el formulario y obtener los datos is_valid() y cleaned_data
        if formulario.is_valid():
            formulario.save()
            
            messages.success(request, "Evento creado correctamente")
            
            return redirect("listaeventos")
    else:
        formulario = EventoForm() # Para GET, formulario vacío
    
    return render(request, 'eventos/evento_form.html', {'formulario': formulario})    
    
    # mensaje = ""
    # # Si el método es POST, significa que se ha enviado el formulario
    # if request.method == "POST":
        # nombre = request.POST.get("nombre", "")
        # direccion = request.POST.get("direccion", "")
        # aforo = request.POST.get("aforo", "")
        # # Para comprobar en terminal
        # print(f"\b--------\bNombre: {nombre}, Dirección: {direccion}, Aforo: {aforo}\b--------\b")
        
        
        # evento = Evento(nombre=nombre, direccion=direccion, aforo=aforo)
        # evento.save()
        # # Volvemos a página principal donde mostraremos un mensaje
        # mensaje = f"Evento '{nombre}' creado correctamente."
        # request.session["mensaje"] = mensaje
        # return redirect("listaeventos")

    # return render(request, 'eventos/nuevo_evento.html', {'mensaje': mensaje})
    
def editarevento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == "POST":
        formulario = EventoForm(request.POST, instance=evento)
        
        if formulario.is_valid():
            formulario.save()
            
            messages.success(request, "Evento actualizado correctamente.")
            return redirect("listaeventos")
    
    else:
        evento = get_object_or_404(Evento, pk=pk)
        
        formulario = EventoForm(instance=evento) # Para GET, formulario con datos del evento
    
    return render(
        request,
        'eventos/evento_form.html',
        {'formulario': formulario, 'action': 'edit'},
    )
    
def contacto(request):
    if request.method == "POST":
        formulario = ContactoForm(request.POST)
        
        if formulario.is_valid():
            contacto = formulario.save(commit=False)
            contacto.usuario_creacion = request.user
            contacto.fecha_creacion = timezone.now()
            contacto.save()
            
            messages.success(request, "Evento creado correctamente")
            return redirect("listaeventos")
    else:
        formulario = ContactoForm()
        
    return render(request, 'eventos/contacto.html', {'formulario': formulario})

def eliminar_evento(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == "POST":
        evento.delete()

        messages.success(
            request,
            "Evento eliminado correctamente."
        )
        return redirect("listaeventos")
    return render(request,"eventos/evento_confirmar.html", {
        "evento":evento})