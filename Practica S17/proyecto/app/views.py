from django.shortcuts import render, redirect
from .models import Curso, Estudiante
from .forms import CursoForm, EstudianteForm

def home(request):
    return render(request, 'app/home.html')

def lista_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'app/lista_cursos.html', {'cursos': cursos})

def agregar_curso(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_cursos')
    else:
        form = CursoForm()
    return render(request, 'app/agregar_curso.html', {'form': form})

def lista_estudiantes(request):
    estudiantes = Estudiante.objects.select_related('curso').all()
    return render(request, 'app/lista_estudiantes.html', {'estudiantes': estudiantes})

def agregar_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm()
    return render(request, 'app/agregar_estudiante.html', {'form': form})
