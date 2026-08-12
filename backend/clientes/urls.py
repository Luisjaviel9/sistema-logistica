from django.urls import path

from .views import (
    importar_clientes,
    actualizar_coordenadas
)


urlpatterns = [

    path(
        'importar/',
        importar_clientes,
        name='importar_clientes'
    ),

    path(
        'actualizar-coordenadas/',
        actualizar_coordenadas,
        name='actualizar_coordenadas'
    ),

]