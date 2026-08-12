from django.contrib import admin
from django.urls import path, include

from despachos.home_views import (
    inicio,
    generar_despachos_view
)


urlpatterns = [

    path(
        '',
        inicio,
        name='inicio'
    ),

    path(
        'generar-despachos/',
        generar_despachos_view,
        name='generar_despachos'
    ),

    path(
        'clientes/',
        include('clientes.urls')
    ),

    path(
        'camiones/',
        include('camiones.urls')
    ),

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        'despachos/',
        include('despachos.urls')
    ),

    path(
        'importaciones/',
        include('importaciones.urls')
    ),

    path(
        'mapa/',
        include('mapas.urls')
    ),

    path(
    "rutas/",
    include("rutas.urls")
    ),

]
