from django.contrib import admin
from .models import Chofer


@admin.register(Chofer)
class ChoferAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'cedula',
        'telefono',
        'licencia',
        'activo',
    )

    search_fields = (
        'nombre',
        'cedula',
    )

    list_filter = (
        'activo',
    )

    list_per_page = 20