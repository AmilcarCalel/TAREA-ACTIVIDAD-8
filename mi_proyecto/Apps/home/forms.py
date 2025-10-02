# Apps/home/forms.py
from django import forms
from .models import Estudiante, Autorizador, Publicacion

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ["carnet", "nombre", "apellido", "correo"]
        labels = {
            "carnet": "Carné",
            "nombre": "Nombres",
            "apellido": "Apellidos",
            "correo": "Correo",
        }
        widgets = {
            "carnet": forms.TextInput(attrs={"class": "form-control", "placeholder": "123456"}),
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "apellido": forms.TextInput(attrs={"class": "form-control"}),
            "correo": forms.EmailInput(attrs={"class": "form-control"}),
        }

class AutorizadorForm(forms.ModelForm):
    class Meta:
        model = Autorizador
        fields = ["nombre", "apellido", "correo"]
        labels = {
            "nombre": "Nombres",
            "apellido": "Apellidos",
            "correo": "Correo",
        }
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "apellido": forms.TextInput(attrs={"class": "form-control"}),
            "correo": forms.EmailInput(attrs={"class": "form-control"}),
        }

class PublicacionForm(forms.ModelForm):
    class Meta:
        model = Publicacion
        fields = ["titulo", "contenido", "autor", "autorizado_por"]
        labels = {
            "titulo": "Título",
            "contenido": "Contenido",
            "autor": "Autor (estudiante)",
            "autorizado_por": "Autorizado por",
        }
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
            "contenido": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Escribe el contenido aquí..."}),
            "autor": forms.Select(attrs={"class": "form-select"}),
            "autorizado_por": forms.Select(attrs={"class": "form-select"}),
        }
