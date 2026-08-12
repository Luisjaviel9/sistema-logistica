from django.urls import path

from .views import sincronizar_rutas_view


urlpatterns = [

    path(

        "sincronizar/",

        sincronizar_rutas_view,

        name="sincronizar_rutas"

    ),

]