from django.contrib import admin
from .models import Estudiante      
# Register your models here.

admin.site.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('Curso', 'Apellidos', 'Nombres', 'Codigo_foto')