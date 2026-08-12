from django.db import models
from django.db.models import Sum

from camiones.models import Camion
from choferes.models import Chofer


class Despacho(models.Model):

    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('EN_RUTA', 'En Ruta'),
        ('ENTREGADO', 'Entregado'),
    ]

    fecha = models.DateField()

    ruta = models.CharField(max_length=10)

    camion = models.ForeignKey(
        Camion,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    chofer = models.ForeignKey(
        Chofer,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    total_libras = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='PENDIENTE'
    )

    def actualizar_total_libras(self):

        total = self.pedido_set.aggregate(
            total=Sum('libras_programadas')
        )['total'] or 0

        self.total_libras = total
        self.save()

    def __str__(self):

        return f"{self.fecha} - {self.ruta}"