from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('equipos/', views.equipos_view, name='equipos'),
    path('equipos/<int:id>/', views.detalle_equipo, name='detalle_equipo'),
    path('fans/', views.fans_view, name='fans'),
]