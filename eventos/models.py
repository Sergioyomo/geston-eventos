from django.db import models

# Create your models here.

class Lugar(models.Model):
    nombre = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.nombre}"

class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=100)
    aforo = models.PositiveIntegerField()
    disponible = models.BooleanField(default=True)
    email = models.EmailField(max_length=100, blank=True, null=True)
    fecha = models.DateField(blank=True, null=True)
    precio = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    
    def __str__(self):
        return f"{self.nombre}"

class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    asunto = models.CharField(max_length=100, blank=True, null=True)
    mensaje = models.TextField()
    telefono = models.CharField(max_length=20, blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True, null=True)
    usuario_creacion = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"{self.nombre} - {self.email}"