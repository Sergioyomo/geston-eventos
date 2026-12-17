
from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import *
from django.contrib import messages
#from django.utils import timezone

# Create your views here.

def listaactividades(request): 
    actividades = Actividad.objects.all().order_by('nombre')
    categorias = Actividad.Categorias.choices 
    # Dentro de esta vista capturamos el evento de Filtro de lista_eventos.html
    fecha = request.GET.get("fecha", "")
    if fecha:
        actividades = actividades.filter(fecha=fecha)

    categoria = request.GET.get("categoria", "")
    if categoria:
        actividades = actividades.filter(categoria=categoria)

    precio = request.GET.get("precio", "")
    if precio:
        actividades = actividades.filter(precio=precio)
        
    mensaje = request.session.pop("mensaje", "")
    context = {
        "actividades": actividades,
        "fecha": fecha,
        "categoria": categoria,
        "precio": precio,
        "categorias": categorias,
    }
    return render(request, "eventos/lista_actividades.html", context)

def buscaractividad(request):
    formulario = BuscarActividadForm(request.GET)
    actividades = Actividad.objects.all().order_by('nombre')
    if formulario.is_valid():
        nombre = formulario.cleaned_data["nombre"]
        if nombre:
            actividades = actividades.filter(nombre__icontains=nombre)
    context = {
        "actividades":actividades,
        "formulario":formulario,       
    }
    return render(request,"eventos/buscar_actividad.html", context)


def nuevaactividad(request):
    if request.method == "POST":
        formulario = ActividadForm(request.POST, request.FILES) # Para POST, formulario con datos
        
        # Métodos recomendado para validar el formulario y obtener los datos is_valid() y cleaned_data
        if formulario.is_valid():
            formulario.save()
            
            messages.success(request, "Actividad creada correctamente")
            
            return redirect("listaactividades")
    else:
        formulario = ActividadForm() # Para GET, formulario vacío
    
    return render(request, 'eventos/evento_form.html', {'formulario': formulario})

def eliminar_actividad(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    if request.method == "POST":
        actividad.delete()

        messages.success(
            request,
            "Actividad eliminada correctamente."
        )
        return redirect("listaactividades")
    return render(request,"eventos/evento_confirmar.html", {
        "actividad":actividad})

def editaractividad(request, pk):
    evento = get_object_or_404(Actividad, pk=pk)
    if request.method == "POST":
        formulario = ActividadForm(request.POST, request.FILES, instance=evento)
        
        if formulario.is_valid():
            formulario.save()
            
            messages.success(request, "Actividad actualizada correctamente.")
            return redirect("listaactividades")
    
    else:
        actividad = get_object_or_404(Actividad, pk=pk)
        
        formulario = ActividadForm(instance=actividad) # Para GET, formulario con datos del evento
    
    return render(
        request,
        'eventos/evento_form.html',
        {'formulario': formulario, 'action': 'edit'},
    )
def detalleactividad(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    formulario = ActividadForm(instance=actividad)
    return render(request, "eventos/evento_form.html", {"formulario": formulario,'action': 'detail','actividad':actividad})


def nuevainscripcion(request):
    if request.method == "POST":
        formulario = InscripcionForm(request.POST) # Para POST, formulario con datos
        
        # Métodos recomendado para validar el formulario y obtener los datos is_valid() y cleaned_data
        if formulario.is_valid():
            formulario.save()
            
            messages.success(request, "Inscripcion creada correctamente")
            
            return redirect("listaactividades")
    else:
        formulario = InscripcionForm() # Para GET, formulario vacío
    
    return render(request, 'eventos/inscripcion_form.html', {'formulario': formulario})


"""
def nuevoevento(request):
    if request.method == "POST":
        formulario = EventoForm(request.POST, request.FILES) # Para POST, formulario con datos
        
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
        formulario = EventoForm(request.POST, request.FILES, instance=evento)
        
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
"""