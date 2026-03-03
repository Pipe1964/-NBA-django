from django.shortcuts import render, get_object_or_404
from .models import Equipo, Fan


def index(request):
    return render(request, 'home/index.html')


def equipos_view(request):
    equipos = Equipo.objects.all()
    return render(request, 'home/equipos.html', {'equipos': equipos})


def detalle_equipo(request, id):
    equipo = get_object_or_404(Equipo, id=id)
    jugador_destacado = equipo.jugador_set.filter(destacado=True).first()

    return render(request, 'home/detalle_equipo.html', {
        'equipo': equipo,
        'jugador_destacado': jugador_destacado
    })


def fans_view(request):
    fans = Fan.objects.all()
    return render(request, 'home/fans.html', {'fans': fans})