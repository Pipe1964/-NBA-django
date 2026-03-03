from django.shortcuts import render
from .models import equipos

# Create your views here.


def equipos(request):
    equipos = equipos.objects.all ()
    return render (request, '')    