from django import forms
from django.utils.html import format_html
from .models import *

# Función validadora: antes de la clase
def validar_email_evento(valor):
    if not valor.lower().endswith(("@gmail.com", "@hotmail.com")):
        raise forms.ValidationError("Usa Gmail o Hotmail.")


# class EventoForm(forms.Form):
    # nombre = forms.CharField(max_length=200, label="Nombre: ", required=True)
    # direccion = forms.CharField(max_length=100, label='Dirección: ')
    # aforo = forms.IntegerField(
            # min_value=0,
            # max_value=500,
            # label="Aforo: ",
            # help_text=format_html( #Format_html no requerido, cosa vista por cuenta propia.
                # '<span style="color: gray;">{}</span>',
                # "Aforo máximo permitido en EL EVENTO",
            # ),
    # )
    # disponible = forms.BooleanField(
        # label="Disponible",
        # required=False,
        # initial=True,
    # )
    
    # # Datos no existentes en la base de dato, para hacer pruebas - ABAJO
    # email = forms.EmailField(
        # min_length=15, 
        # required=True,
        # help_text="Solo se admite @gmail.com y @hotmail.com", 
        # error_messages= {
            # "required": "Este campo es obligatorio",
            # "min_length": "El campo debe contener al menos 15 carácteres contando el @",
        # },
        # label="Correo electrónico",      
        # validators=[validar_email_evento],
    # )
    
    # # VALIDACIONES, CLEANERS, ETC. - ABAJO
    # # Validación de aforo mínimo permitido
    # def clean_aforo(self):
        # aforo = self.cleaned_data["aforo"]
    
        # if aforo < 50:
            # raise forms.ValidationError(
                # "El aforo mínimo permitido es de 50 personas."
            # )
        # return aforo
    # # Agrupacion de clean de nombre y direccion 
    # def clean(self):
        # datos = super().clean()
        # nombre = datos.get("nombre")
        # direccion = datos.get("direccion")

        # if nombre and direccion and nombre.strip().lower() == direccion.strip().lower():
            # self.add_error("direccion", "La dirección no puede ser igual al nombre.")

        # return datos
    
class EventoForm(forms.ModelForm):
    # Los campos que declaremos por encima de la clase Meta sobreescriben 
    # los campos del modelo, por lo que podemos añadir validaciones, help_text, etc.
    # Por ejemplo, para el campo precio, podemos añadir un validador propio.
    precio = forms.DecimalField(
        max_digits=5,
        decimal_places=2,
        required=False,
        help_text="El precio no puede ser negativo.",
    )
    
    class Meta:
        model = Evento
        fields = '__all__'
        # Si excluimos un campo que pasa por un cleaner en views.py se producirá un error por validación. 
        # No se deben excluir campos que sea necesarios para la validación.
        exclude = [""]
        labels = {
            'direccion': 'Dirección del evento',
        }
        widgets = {
            'direccion': forms.Textarea(attrs={'rows': 2, 'cols': 40}),
            'fecha':forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }
        
    def clean_precio(self):

        precio = self.cleaned_data["precio"]

        if precio < 0:
            raise forms.ValidationError(
                "El precio no puede ser negativo."
            )

        return precio
    
class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = '__all__'
        labels = {
            'nombre': 'Nombre del contacto',
            'email': 'Correo electrónico',
            'mensaje': 'Mensaje del contacto',
            'telefono': 'Teléfono de contacto',
        }
        exclude = ['usuario_creacion', 'fecha_creacion']