from django.db import models

class Estudiante(models.Model):
    curso = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    nombres = models.CharField(max_length=100)
    codigo_foto = models.CharField(max_length=100)
   

    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.curso})"