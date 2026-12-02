from django.db import models

# Create your models here.

class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=100)
    aforo = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.nombre}"