# camiones/service.py

from .models import Camion


def obtener_camion_automatico(total_libras):

    camiones = (
        Camion.objects
        .filter(
            activo=True,
            disponible=True
        )
        .order_by('capacidad_libras')
    )

    # Buscar primero camiones con al menos 50% de uso

    for camion in camiones:

        porcentaje = camion.porcentaje_uso(
            total_libras
        )

        if (
            total_libras <= camion.capacidad_operativa
            and porcentaje >= 50
        ):
            return camion

    # Si no existe uno, tomar el más pequeño posible

    for camion in camiones:

        if total_libras <= camion.capacidad_operativa:
            return camion

    return None