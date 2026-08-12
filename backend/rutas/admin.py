from django.contrib import admin

from .models import Ruta


@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):

    list_display = (

        "numero",

        "zona",

        "tipo",

        "permite_dividir",

        "permite_balanceo",

        "max_clientes",

        "max_libras",

        "prioridad",

        "activa",

    )

    list_editable = (

        "permite_dividir",

        "permite_balanceo",

        "max_clientes",

        "max_libras",

        "prioridad",

        "activa",

    )

    list_filter = (

        "tipo",

        "permite_dividir",

        "permite_balanceo",

        "activa",

    )

    search_fields = (

        "zona",

    )

    ordering = (

        "numero",

    )