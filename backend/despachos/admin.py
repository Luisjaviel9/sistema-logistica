from django.contrib import admin, messages
from django.db.models import Sum

from .models import Despacho
from pedidos.models import Pedido


class PedidoInline(admin.TabularInline):

    model = Pedido

    extra = 0

    # Mostrar los pedidos ordenados por orden de entrega
    ordering = ('orden_entrega',)

    fields = (
        'numero_ruta',
        'orden_entrega',
        'numero_pedido',
        'cliente',
        'ruta',
        'libras_programadas',
    )

    readonly_fields = (
        'numero_ruta',
        'orden_entrega',
        'numero_pedido',
        'cliente',
        'ruta',
        'libras_programadas',
    )

    can_delete = False


@admin.action(description="Generar despachos automáticamente")
def generar_despachos(modeladmin, request, queryset):

    rutas = (
        Pedido.objects
        .filter(despacho__isnull=True)
        .values('numero_ruta', 'fecha')
        .annotate(total_libras=Sum('libras_programadas'))
        .order_by('numero_ruta')
    )

    cantidad = 0

    for ruta in rutas:

        despacho = Despacho.objects.create(
            fecha=ruta['fecha'],
            ruta=str(ruta['numero_ruta']),
            total_libras=ruta['total_libras']
        )

        Pedido.objects.filter(
            numero_ruta=ruta['numero_ruta'],
            fecha=ruta['fecha'],
            despacho__isnull=True
        ).update(despacho=despacho)

        cantidad += 1

    messages.success(
        request,
        f"Se generaron {cantidad} despachos correctamente."
    )


@admin.register(Despacho)
class DespachoAdmin(admin.ModelAdmin):

    list_display = (
        'fecha',
        'ruta',
        'camion',
        'chofer',
        'total_libras',
        'estado',
    )

    list_filter = (
        'fecha',
        'estado',
    )

    search_fields = (
        'ruta',
        'chofer__nombre',
        'camion__placa',
    )

    ordering = ('-fecha',)

    list_per_page = 20

    actions = [generar_despachos]

    inlines = [PedidoInline]