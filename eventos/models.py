from django.db import models
from .validators import *

# Create your models here.

class Lugar(models.Model):
    nombre = models.CharField(unique=True, max_length=100)
    direccion = models.CharField(max_length=100)
    aforo = models.IntegerField()

    def __str__(self):
        return f"{self.nombre}"

class Organizador(models.Model):
    nombre = models.CharField(unique=True, max_length=100)
    email = models.EmailField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre}"
    
class Actividad(models.Model):
    class Categorias(models.TextChoices):
        PATINAJE = "PAT", "Patinaje sobre hielo"
        SNOWBOARDING = "SNO", "Snowbording"
        SALTO = "SAL", "Salto de longitud"
    
    nombre = models.CharField(max_length=100)
    fecha = models.DateField(blank=True, null=True)
    precio = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    cancelada = models.BooleanField(default=False)
    lugar_id = models.ForeignKey(
        "Lugar", blank=True, related_name="actividades", on_delete=models.CASCADE)
    organizadores = models.ManyToManyField(
        "Organizador", blank=True, related_name="actividades")
    plazas = models.PositiveIntegerField()
    categoria = models.CharField(max_length=3, choices=Categorias.choices, default=Categorias.PATINAJE)
    imagen = models.ImageField(upload_to="eventos/", blank=True, validators=[validar_tamano_archivo])
    
    def __str__(self):
        return f"{self.nombre}"

class FichaActividad(models.Model):
    actividad_id = models.ForeignKey(
        "Actividad", blank=True, related_name="fichasactividades", on_delete=models.CASCADE, unique=True)
    descripcion = models.TextField()
    edad_min = models.IntegerField()
    requiere_inscripcion = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.descripcion} - {self.actividad_id}"
    
class Inscripcion(models.Model):
    actividad_id = models.ForeignKey(
        "Actividad", blank=True, related_name="inscripciones", on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    asistentes = models.IntegerField()
    observaciones = models.TextField()
    
    def __str__(self):
        return f"{self.nombre} - {self.actividad_id}"