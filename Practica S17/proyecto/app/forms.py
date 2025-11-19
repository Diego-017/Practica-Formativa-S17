from django import forms
from .models import Curso, Estudiante

class CursoForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    docente = forms.CharField(max_length=100)


class EstudianteForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    correo = forms.EmailField()
    curso = forms.ModelChoiceField(queryset=Curso.objects.all())


class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = ['nombre', 'docente']

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'correo', 'curso']
