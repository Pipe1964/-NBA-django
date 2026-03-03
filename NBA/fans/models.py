from django.db import models
from equipos.models import Equipo

# Create your models here.

class Fans(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    Equipo_favorito = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='Fans')

    def __str__(self):
        return self.nombre
    
