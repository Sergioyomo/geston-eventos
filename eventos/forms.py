from django import forms
from django.utils.html import format_html
from .models import *
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column


# Función validadora: antes de la clase
def validar_email_evento(valor):
    if not valor.lower().endswith(("@gmail.com", "@hotmail.com")):
        raise forms.ValidationError("Usa Gmail o Hotmail.")


class BuscarActividadForm(forms.Form):
    nombre = forms.CharField(max_length=200, label="Nombre: ", required=True)
    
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
    
class ActividadForm(forms.ModelForm):
    # Los campos que declaremos por encima de la clase Meta sobreescriben 
    # los campos del modelo, por lo que podemos añadir validaciones, help_text, etc.
    # Por ejemplo, para el campo precio, podemos añadir un validador propio.
    #precio = forms.DecimalField(
        #max_digits=5,
        #decimal_places=2,
        #required=False,
        #help_text="El precio no puede ser negativo.",
    #)
    
    class Meta:
        model = Actividad
        fields = '__all__'
        # Si excluimos un campo que pasa por un cleaner en views.py se producirá un error por validación. 
        # No se deben excluir campos que sea necesarios para la validación.
        exclude = [""]
        widgets = {
            'fecha':forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }
    
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.helper = FormHelper()

        self.helper.form_tag = False

        self.helper.layout = Layout(

            Row(
                Column("nombre", css_class="col-md-6"),
                Column("fecha", css_class="col-md-6"),

            ),

            Row(
                Column("precio", css_class="col-md-4"),
                Column("cancelada", css_class="col-md-4"),
                Column("lugar_id", css_class="col-md-4")
            )
            ,

            Row(
                Column("organizadores", css_class="col-md-4"),
                Column("plazas", css_class="col-md-4"),
                Column("categoria", css_class="col-md-4"),
            ),
            "imagen"
        )

    def clean_precio(self):

        precio = self.cleaned_data["precio"]

        if precio < 0:
            raise forms.ValidationError(
                "El precio no puede ser negativo."
            )

        return precio

class InscripcionForm(forms.ModelForm):

    class Meta:
        model = Inscripcion
        fields = '__all__'
        # Si excluimos un campo que pasa por un cleaner en views.py se producirá un error por validación. 
        # No se deben excluir campos que sea necesarios para la validación.
        exclude = [""]
    
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.helper = FormHelper()

        self.helper.form_tag = False

        self.helper.layout = Layout(

            Row(
                Column("nombre", css_class="col-md-6"),
                Column("email", css_class="col-md-6"),

            ),

            Row(
                Column("telefono", css_class="col-md-4"),
                Column("asistentes", css_class="col-md-4"),
                Column("actividad_id", css_class="col-md-4")
            ),
            "observaciones"
        )

            


"""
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

class ReservaForm(forms.Form):

evento = forms.ModelChoiceField(
    queryset=Evento.objects.all()
)

asistentes = forms.IntegerField(
    min_value=1,
    max_value=5
)
"""