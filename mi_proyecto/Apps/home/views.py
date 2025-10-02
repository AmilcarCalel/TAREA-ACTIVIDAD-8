# Apps/home/views.py
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .forms import AutorizadorForm, EstudianteForm, PublicacionForm
from .models import Autorizador, Estudiante, Publicacion


# --------- Páginas principales / listados ----------
def home(request):
    return render(request, "home/home.html")


def estudiantes(request):
    """Listado de estudiantes."""
    qs = Estudiante.objects.all().order_by("apellido", "nombre")
    return render(request, "home/estudiantes.html", {"estudiantes": qs})


def administradores(request):
    """Listado de autorizadores (administradores)."""
    qs = Autorizador.objects.all().order_by("apellido", "nombre")
    return render(request, "home/administradores.html", {"admins": qs})


def acerca(request):
    return render(request, "home/acerca.html")


def publicaciones(request):
    """Listado de publicaciones."""
    pubs = (
        Publicacion.objects
        .select_related("autor", "autorizado_por")
        .order_by("-id")
    )
    return render(request, "home/publicaciones.html", {"publicaciones": pubs})


# --------- Formularios (crear) ----------
def estudiante_create(request):
    """Crear estudiante vía formulario."""
    if request.method == "POST":
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Estudiante agregado correctamente.")
            return redirect("estudiantes")
    else:
        form = EstudianteForm()
    return render(request, "home/estudiante_form.html", {"form": form})


def autorizador_create(request):
    """Crear autorizador (administrador) vía formulario."""
    if request.method == "POST":
        form = AutorizadorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Autorizador agregado correctamente.")
            return redirect("administradores")
    else:
        form = AutorizadorForm()
    return render(request, "home/autorizador_form.html", {"form": form})


def publicacion_create(request):
    """Crear publicación vía formulario."""
    if request.method == "POST":
        form = PublicacionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Publicación creada correctamente.")
            return redirect("publicaciones")
    else:
        form = PublicacionForm()
    return render(request, "home/publicacion_form.html", {"form": form})


# --------- NUEVO: Vistas de VER (Detail) ----------
def estudiante_detail(request, pk: int):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    return render(request, "home/estudiante_detail.html", {"estudiante": estudiante})


def autorizador_detail(request, pk: int):
    autorizador = get_object_or_404(Autorizador, pk=pk)
    return render(request, "home/autorizador_detail.html", {"autorizador": autorizador})


def publicacion_detail(request, pk: int):
    publicacion = (
        Publicacion.objects
        .select_related("autor", "autorizado_por")
        .filter(pk=pk)
        .first()
    )
    publicacion = publicacion or get_object_or_404(Publicacion, pk=pk)
    return render(request, "home/publicacion_detail.html", {"publicacion": publicacion})


# --------- NUEVO: Vistas de EDITAR (Update) ----------
def estudiante_update(request, pk: int):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    if request.method == "POST":
        form = EstudianteForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            messages.success(request, "Estudiante actualizado correctamente.")
            return redirect("estudiante_detail", pk=estudiante.pk)
    else:
        form = EstudianteForm(instance=estudiante)
    # Reutiliza el template del create
    return render(request, "home/estudiante_form.html", {
        "form": form,
        "modo": "editar",
        "estudiante": estudiante,
    })


def autorizador_update(request, pk: int):
    autorizador = get_object_or_404(Autorizador, pk=pk)
    if request.method == "POST":
        form = AutorizadorForm(request.POST, instance=autorizador)
        if form.is_valid():
            form.save()
            messages.success(request, "Autorizador actualizado correctamente.")
            return redirect("autorizador_detail", pk=autorizador.pk)
    else:
        form = AutorizadorForm(instance=autorizador)
    return render(request, "home/autorizador_form.html", {
        "form": form,
        "modo": "editar",
        "autorizador": autorizador,
    })


def publicacion_update(request, pk: int):
    publicacion = get_object_or_404(Publicacion, pk=pk)
    if request.method == "POST":
        form = PublicacionForm(request.POST, instance=publicacion)
        if form.is_valid():
            form.save()
            messages.success(request, "Publicación actualizada correctamente.")
            return redirect("publicacion_detail", pk=publicacion.pk)
    else:
        form = PublicacionForm(instance=publicacion)
    return render(request, "home/publicacion_form.html", {
        "form": form,
        "modo": "editar",
        "publicacion": publicacion,
    })
