from django.contrib import admin
from .models import Alumno, Carrera, Curso, Profesor, Inscripcion

admin.site.register(Alumno)
admin.site.register(Carrera)
admin.site.register(Curso)
admin.site.register(Profesor)
admin.site.register(Inscripcion)