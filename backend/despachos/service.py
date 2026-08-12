from django.db.models import Sum, Count

from django.db.models import Sum, Count

from .models import Despacho
from pedidos.models import Pedido
from camiones.models import Camion


def generar_despachos():
    
    print("USANDO NUEVA LOGICA DE CAMIONES")

    rutas = (

        Pedido.objects
        .filter(despacho__isnull=True)
        .values('ruta', 'fecha')
        .annotate(
            total_libras=Sum('libras_programadas'),
            total_pedidos=Count('id')
        )
        .order_by('ruta')

    )

    cantidad = 0

    camiones_usados = []

    for ruta in rutas:

        camion = None

        camiones_disponibles = (

            Camion.objects
            .filter(
                activo=True,
                disponible=True
            )
            .exclude(
                id__in=camiones_usados
            )
            .order_by('capacidad_libras')

        )

        for c in camiones_disponibles:

            if ruta['total_libras'] <= c.capacidad_operativa:

                camion = c
                camiones_usados.append(c.id)
                break

        print(
            f"Ruta {ruta['ruta']} | "
            f"Libras: {ruta['total_libras']} | "
            f"Camión: {camion}"
        )

        despacho = Despacho.objects.create(

            fecha=ruta['fecha'],

            ruta=str(ruta['ruta']),

            camion=camion,

            total_libras=ruta['total_libras']

        )

        Pedido.objects.filter(

            ruta=ruta['ruta'],

            fecha=ruta['fecha'],

            despacho__isnull=True

        ).update(
            despacho=despacho
        )

        cantidad += 1

    return cantidad