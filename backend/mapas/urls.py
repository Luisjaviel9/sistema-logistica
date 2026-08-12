from django.urls import path

from .views import mapa_rutas


urlpatterns = [

    path(
        '',
        mapa_rutas,
        name='mapa_rutas'
    ),

]