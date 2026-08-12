from django.contrib import admin

from .models import Camion


@admin.register(Camion)
class CamionAdmin(admin.ModelAdmin):

    list_display = (
        'placa',
        'capacidad_libras',
        'capacidad_operativa',
        'nivel_maximo',
        'disponible',
        'activo'
    )

    list_editable = (
        'disponible',
        'activo',
    )

    list_filter = (
        'nivel_maximo',
        'disponible',
        'activo'
    )

    ordering = (
        'nivel_maximo',
        'capacidad_libras'
    )

    search_fields = (
        'placa',
    )