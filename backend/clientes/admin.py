from django.contrib import admin
from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):

    list_display = (
        'codigo',
        'nombre',
        'ruta',
        'provincia',
        'municipio',
    )

    search_fields = (
        'codigo',
        'nombre',
    )

    list_filter = (
        'provincia',
        'ruta',
    )

    list_per_page = 50