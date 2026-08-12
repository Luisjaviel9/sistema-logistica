from django.urls import path

from .views import (
    lista_camiones,
    crear_camion,
    editar_camion,
    eliminar_camion,
)


urlpatterns = [

    path(
        '',
        lista_camiones,
        name='lista_camiones'
    ),

    path(
        'nuevo/',
        crear_camion,
        name='crear_camion'
    ),

    path(
        '<int:pk>/editar/',
        editar_camion,
        name='editar_camion'
    ),

    path(
        '<int:pk>/eliminar/',
        eliminar_camion,
        name='eliminar_camion'
    ),

]