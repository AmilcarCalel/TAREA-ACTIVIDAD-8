from django.db import models

# 1. Estudiantes que publican noticias
class Estudiante(models.Model):
    carnet = models.CharField(max_length=10, unique=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.carnet})"


# 2. Estudiantes que autorizan publicaciones
class Autorizador(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# 3. Publicaciones
class Publicacion(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    # Relaciones
    autor = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    autorizado_por = models.ForeignKey(Autorizador, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.titulo
