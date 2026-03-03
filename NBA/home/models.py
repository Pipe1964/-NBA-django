from django.db import models


class Equipo(models.Model):
    nombre = models.CharField(max_length=200, unique=True)
    ciudad = models.CharField(max_length=200)
    entrenador = models.CharField(max_length=200)
    titulos = models.IntegerField(default=0)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='equipos/', null=True, blank=True)
    color_principal = models.CharField(max_length=7, default="#1d428a")

    def __str__(self):
        return self.nombre


class Jugador(models.Model):
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=200)
    posicion = models.CharField(max_length=100)
    destacado = models.BooleanField(default=False)
    imagen = models.ImageField(upload_to='jugadores/', null=True, blank=True)

    def __str__(self):
        return self.nombre


class Fan(models.Model):
    nombre = models.CharField(max_length=200)
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='fans/', null=True, blank=True)

    def __str__(self):
        return self.nombre