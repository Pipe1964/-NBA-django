from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Equipo, Jugador,Fan

admin.site.register(Equipo)
admin.site.register(Jugador)
admin.site.register(Fan)

