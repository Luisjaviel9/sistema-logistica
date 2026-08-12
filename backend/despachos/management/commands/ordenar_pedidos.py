from django.core.management.base import BaseCommand

from despachos.models import Despacho


class Command(BaseCommand):

    help = "Reordena los pedidos de cada despacho"

    def handle(self, *args, **kwargs):

        for despacho in Despacho.objects.all():

            pedidos = despacho.pedido_set.order_by(
                'orden_entrega',
                'numero_pedido'
            )

            contador = 1

            for pedido in pedidos:

                pedido.orden_entrega = contador
                pedido.save()

                contador += 1

            despacho.actualizar_total_libras()

            self.stdout.write(
                f"Ruta {despacho.ruta} actualizada"
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Todos los despachos fueron reorganizados"
            )
        )