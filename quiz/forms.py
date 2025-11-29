from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Estacion, Pregunta, Opcion, Usuario
from django.forms import inlineformset_factory


class AdminLoginForm(AuthenticationForm):
    """Formulario de login para administradores"""
    username = forms.CharField(
        label='Usuario',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese su usuario',
            'autofocus': True
        })
    )
    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingrese su contraseña'
        })
    )
    
    error_messages = {
        'invalid_login': "Por favor ingresa un usuario y contraseña válidos",
        'inactive': "Esta cuenta está inactiva.",
    }


class UsuarioRegistroForm(forms.ModelForm):
    """Formulario para registro de usuarios (visitantes)"""
    class Meta:
        model = Usuario
        fields = ['nombreUsuario']
        widgets = {
            'nombreUsuario': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Ingrese su nombre',
                'required': True
            })
        }
        labels = {
            'nombreUsuario': '¿Cómo te llamas?'
        }


class EstacionForm(forms.ModelForm):
    """Formulario para crear/editar estaciones"""
    class Meta:
        model = Estacion
        fields = ['nombre', 'descripcion', 'activa']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Estación de Fauna'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Descripción de la estación...'
            }),
            'activa': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'nombre': 'Nombre de la Estación',
            'descripcion': 'Descripción',
            'activa': 'Estación Activa'
        }


class PreguntaForm(forms.ModelForm):
    """Formulario para crear/editar preguntas"""
    class Meta:
        model = Pregunta
        fields = ['estacion', 'texto', 'puntos', 'tiempoLimite', 'imageURL', 'activa']
        widgets = {
            'estacion': forms.Select(attrs={
                'class': 'form-control'
            }),
            'texto': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': '¿Cuál es la pregunta?'
            }),
            'puntos': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'value': 10
            }),
            'tiempoLimite': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 5,
                'max': 300,
                'value': 30
            }),
            'imageURL': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'activa': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'estacion': 'Estación',
            'texto': 'Pregunta',
            'puntos': 'Puntos',
            'tiempoLimite': 'Tiempo Límite (segundos)',
            'imageURL': 'Imagen de Apoyo (opcional)',
            'activa': 'Pregunta Activa'
        }


class OpcionForm(forms.ModelForm):
    """Formulario para opciones de respuesta"""
    class Meta:
        model = Opcion
        fields = ['texto', 'esCorrecta']
        widgets = {
            'texto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Opción de respuesta'
            }),
            'esCorrecta': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }
        labels = {
            'texto': 'Texto de la Opción',
            'esCorrecta': '¿Es la respuesta correcta?'
        }


# Formset para opciones de una pregunta
OpcionFormSet = inlineformset_factory(
    Pregunta,
    Opcion,
    form=OpcionForm,
    extra=4,
    min_num=2,
    max_num=4,
    validate_min=True,
    can_delete=True
)
