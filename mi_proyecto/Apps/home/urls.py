from django.contrib import admin
from django.urls import path
from Apps.home import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Listados
    path('', views.home, name='home'),
    path('estudiantes/', views.estudiantes, name='estudiantes'),
    path('administradores/', views.administradores, name='administradores'),
    path('acerca-de/', views.acerca, name='acerca'),
    path('publicaciones/', views.publicaciones, name='publicaciones'),

    # Formularios (crear)
    path('estudiantes/nuevo/', views.estudiante_create, name='estudiante_create'),
    path('administradores/nuevo/', views.autorizador_create, name='autorizador_create'),
    path('publicaciones/nueva/', views.publicacion_create, name='publicacion_create'),

   
    # Estudiantes
    path('estudiantes/<int:pk>/', views.estudiante_detail, name='estudiante_detail'),           # VER
    path('estudiantes/<int:pk>/editar/', views.estudiante_update, name='estudiante_update'),    # EDITAR

    # Administradores 
    path('administradores/<int:pk>/', views.autorizador_detail, name='autorizador_detail'),     # VER
    path('administradores/<int:pk>/editar/', views.autorizador_update, name='autorizador_update'),  # EDITAR

    # Publicaciones
    path('publicaciones/<int:pk>/', views.publicacion_detail, name='publicacion_detail'),       # VER
    path('publicaciones/<int:pk>/editar/', views.publicacion_update, name='publicacion_update'),# EDITAR
]
