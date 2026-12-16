from django.core.exceptions import ValidationError


def validar_tamano_archivo(archivo):

    limite = 5 * 1024 * 1024

    if archivo.size > limite:

        raise ValidationError(
            "El archivo no puede superar los 5 MB."
        )