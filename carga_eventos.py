# Carga de eventos de prueba

import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gestioneventos.settings")
django.setup()

from eventos.models import Evento


eventos = [
    {"nombre": "Concierto de verano", "direccion": "Plaza Mayor", "aforo": 500},
    {"nombre": "Feria gastronómica", "direccion": "Parque Central", "aforo": 300},
    {"nombre": "Festival de cine", "direccion": "Teatro Municipal", "aforo": 150},
    {"nombre": "Mercado artesanal", "direccion": "Calle del Mercado", "aforo": 200},
    {"nombre": "Noche de teatro", "direccion": "Auditorio Municipal", "aforo": 250},
]

for datos in eventos:
    Evento.objects.get_or_create(
        nombre=datos["nombre"],
        defaults={
            "direccion": datos["direccion"],
            "aforo": datos["aforo"],
        },
    )