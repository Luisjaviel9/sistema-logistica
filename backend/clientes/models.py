from django.db import models


class Cliente(models.Model):

    codigo = models.CharField(
        max_length=20,
        unique=True
    )

    nombre = models.CharField(
        max_length=200
    )

    ruta = models.IntegerField(
        null=True,
        blank=True
    )

    orden_entrega = models.IntegerField(
        null=True,
        blank=True
    )

    vendedor = models.CharField(
        max_length=100,
        blank=True
    )

    provincia = models.CharField(
        max_length=100,
        default='SIN DEFINIR'
    )

    municipio = models.CharField(
        max_length=100,
        blank=True
    )

    sector = models.CharField(
        max_length=100,
        blank=True
    )

    direccion = models.TextField(
        blank=True
    )

    latitud = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    longitud = models.DecimalField(
        max_digits=10,
        decimal_places=7,
        null=True,
        blank=True
    )

    horario_recibe_hasta = models.TimeField(
        null=True,
        blank=True
    )

    activo = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.nombre