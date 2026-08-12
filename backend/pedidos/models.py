from django.db import models
from clientes.models import Cliente


class Pedido(models.Model):

    numero_pedido = models.IntegerField(unique=True)

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )

    despacho = models.ForeignKey(
        'despachos.Despacho',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # Lo dejamos temporalmente
    numero_ruta = models.IntegerField(
        null=True,
        blank=True
    )

    # Ahora representa la Ruta 1, Ruta 2, Ruta 3...
    ruta = models.IntegerField(
        null=True,
        blank=True
    )

    # Ficha del camión: R65, F119, etc.
    camion = models.CharField(
        max_length=10,
        blank=True
    )

    orden_entrega = models.IntegerField(
        null=True,
        blank=True
    )

    libras_programadas = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    fecha = models.DateField()

    def __str__(self):
        return f"Pedido {self.numero_pedido}"