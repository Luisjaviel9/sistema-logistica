from django.urls import path

from .views import (
    imprimir_despacho,
    imprimir_todas_rutas,
)


urlpatterns = [

    path(
        '<int:pk>/imprimir/',
        imprimir_despacho,
        name='imprimir_despacho'
    ),

    path(
        'imprimir-todas/',
        imprimir_todas_rutas,
        name='imprimir_todas_rutas'
    ),

]