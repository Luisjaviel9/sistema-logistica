from django.shortcuts import render

from pedidos.models import Pedido


def mapa_rutas(request):

    pedidos = Pedido.objects.select_related(
        'cliente'
    ).filter(
        cliente__latitud__isnull=False,
        cliente__longitud__isnull=False
    )

    clientes = []

    for pedido in pedidos:

        clientes.append({

            'nombre': pedido.cliente.nombre,

            'latitud': float(
                pedido.cliente.latitud
            ),

            'longitud': float(
                pedido.cliente.longitud
            ),

            'ruta': pedido.ruta,

            'pedido': pedido.numero_pedido,

            'libras': float(
                pedido.libras_programadas
            )

        })

    return render(
        request,
        'mapas/mapa.html',
        {
            'clientes': clientes
        }
    )