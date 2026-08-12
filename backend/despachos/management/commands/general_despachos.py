from django.core.management.base import BaseCommand
from django.db.models import Sum

from pedidos.models import Pedido
from despachos.models import Despacho


class Command(BaseCommand):

    help = "Genera despachos automáticamente"

    def handle(self, *args, **kwargs):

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

            actualizados = Pedido.objects.filter(
                numero_ruta=ruta['numero_ruta'],
                fecha=ruta['fecha'],
                despacho__isnull=True
            ).update(despacho=despacho)

            self.stdout.write(
                f"Ruta {ruta['numero_ruta']} -> "
                f"{actualizados} pedidos asignados"
            )

            cantidad += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Se crearon {cantidad} despachos correctamente"
            )
        )