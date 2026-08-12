from django.db import models


class Camion(models.Model):

    ficha = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True
    )

    placa = models.CharField(
        max_length=20,
        unique=True
    )

    descripcion = models.CharField(
        max_length=100,
        blank=True
    )

    capacidad_libras = models.IntegerField()

    nivel_maximo = models.IntegerField(
        default=1
    )

    disponible = models.BooleanField(
        default=True
    )

    activo = models.BooleanField(
        default=True
    )

    @property
    def capacidad_operativa(self):

        return int(
            self.capacidad_libras * 0.95
        )

    @property
    def capacidad_minima_recomendada(self):

        return int(
            self.capacidad_operativa * 0.50
        )

    def porcentaje_uso(self, libras):

        if self.capacidad_operativa == 0:
            return 0

        return round(
            (float(libras) / self.capacidad_operativa) * 100,
            2
        )

    def __str__(self):

        return self.ficha or self.placa