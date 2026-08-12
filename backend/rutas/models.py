from django.db import models


class Ruta(models.Model):

    TIPOS_RUTA = [

        ("NORMAL", "Normal"),

        ("HOTELES", "Hoteles"),

        ("URBANA", "Urbana"),

        ("LARGA", "Larga Distancia"),

    ]

    numero = models.PositiveIntegerField(
        unique=True,
        verbose_name="Número de ruta"
    )

    zona = models.CharField(
        max_length=100,
        verbose_name="Zona"
    )

    tipo = models.CharField(
        max_length=30,
        choices=TIPOS_RUTA,
        default="NORMAL"
    )

    permite_dividir = models.BooleanField(
        default=False,
        verbose_name="Permite dividir la ruta"
    )

    permite_balanceo = models.BooleanField(
        default=True,
        verbose_name="Permite balancear pedidos"
    )

    max_clientes = models.PositiveIntegerField(
        default=20,
        verbose_name="Máximo de clientes"
    )

    max_libras = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=7000,
        verbose_name="Máximo de libras"
    )

    prioridad = models.PositiveIntegerField(
        default=1,
        verbose_name="Prioridad"
    )

    activa = models.BooleanField(
        default=True
    )

    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones"
    )

    class Meta:

        ordering = ["numero"]

        verbose_name = "Ruta"

        verbose_name_plural = "Rutas"

    def __str__(self):

        return f"Ruta {self.numero} - {self.zona}"