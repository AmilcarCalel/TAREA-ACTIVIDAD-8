from django.contrib import admin
from .models import Estudiante, Autorizador, Publicacion

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ("carnet", "apellido", "nombre", "correo")
    search_fields = ("carnet", "nombre", "apellido", "correo")
    list_per_page = 20

@admin.register(Autorizador)
class AutorizadorAdmin(admin.ModelAdmin):
    list_display = ("apellido", "nombre", "correo")
    search_fields = ("nombre", "apellido", "correo")
    list_per_page = 20

@admin.register(Publicacion)
class PublicacionAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "autorizado_por", "fecha")
    list_filter = ("fecha",)
    search_fields = ("titulo", "contenido", "autor__nombre", "autor__apellido", "autorizado_por__nombre", "autorizado_por__apellido")
    autocomplete_fields = ("autor", "autorizado_por")
    date_hierarchy = "fecha"
