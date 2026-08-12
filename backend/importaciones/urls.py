from django.urls import path

from .views import subir_excel


urlpatterns = [

    path(
        'subir/',
        subir_excel,
        name='subir_excel'
    ),

]