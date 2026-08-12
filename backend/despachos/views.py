from django.shortcuts import render, get_object_or_404
from django.db.models import Sum

from .models import Despacho
from pedidos.models import Pedido
from camiones.models import Camion


def imprimir_despacho(request, pk):

    despacho = get_object_or_404(
        Despacho,
        pk=pk
    )

    pedidos = list(

        Pedido.objects
        .filter(despacho=despacho)
        .order_by(
            'orden_entrega',
            'cliente__nombre',
            'numero_pedido'
        )

    )

    mapa_ordenes = {}
    contador = 1

    for pedido in pedidos:

        if pedido.orden_entrega is None:

            pedido.orden_mostrar = ''

            continue

        if pedido.orden_entrega not in mapa_ordenes:

            mapa_ordenes[
                pedido.orden_entrega
            ] = contador

            contador += 1

        pedido.orden_mostrar = mapa_ordenes[
            pedido.orden_entrega
        ]

    return render(
        request,
        'despachos/imprimir.html',
        {
            'despacho': despacho,
            'pedidos': pedidos,
        }
    )


def imprimir_todas_rutas(request):

    despachos = sorted(
        Despacho.objects.all(),
        key=lambda x: int(x.ruta)
    )

    for despacho in despachos:

        pedidos = list(

            Pedido.objects
            .filter(despacho=despacho)
            .order_by(
                'orden_entrega',
                'cliente__nombre',
                'numero_pedido'
            )

        )

        mapa_ordenes = {}
        contador = 1

        for pedido in pedidos:

            if pedido.orden_entrega is None:

                pedido.orden_mostrar = ''

                continue

            if pedido.orden_entrega not in mapa_ordenes:

                mapa_ordenes[
                    pedido.orden_entrega
                ] = contador

                contador += 1

            pedido.orden_mostrar = mapa_ordenes[
                pedido.orden_entrega
            ]

        despacho.pedidos_ordenados = pedidos

    total_pedidos = Pedido.objects.count()

    total_libras = (
        Pedido.objects.aggregate(
            total=Sum('libras_programadas')
        )['total'] or 0
    )

    camiones_disponibles = Camion.objects.filter(
        activo=True,
        disponible=True
    )

    cantidad_camiones = camiones_disponibles.count()

    capacidad_total = sum(
        camion.capacidad_libras
        for camion in camiones_disponibles
    )

    capacidad_operativa_total = sum(
        camion.capacidad_operativa
        for camion in camiones_disponibles
    )

    porcentaje_uso_general = 0

    if capacidad_operativa_total > 0:

        porcentaje_uso_general = round(
            (float(total_libras) / capacidad_operativa_total) * 100,
            2
        )

    return render(
        request,
        'despachos/imprimir_todas.html',
        {
            'despachos': despachos,
            'total_pedidos': total_pedidos,
            'total_libras': total_libras,
            'cantidad_camiones': cantidad_camiones,
            'capacidad_total': capacidad_total,
            'capacidad_operativa_total': capacidad_operativa_total,
            'porcentaje_uso_general': porcentaje_uso_general,
        }
    )