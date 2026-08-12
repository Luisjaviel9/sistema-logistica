from django.contrib import admin
from .models import Pedido


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):

    list_display = (
        'ruta',
        'orden_entrega',
        'numero_pedido',
        'camion',
        'cliente',
        'libras_programadas',
        'despacho',
    )

    list_filter = (
        'ruta',
        'camion',
        'fecha',
    )

    search_fields = (
        'numero_pedido',
        'cliente__nombre',
        'camion',
    )

    ordering = (
        'ruta',
        'orden_entrega',
        'numero_pedido',
    )

    list_per_page = 50