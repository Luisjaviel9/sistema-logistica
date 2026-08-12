from django.db import models


class ImportacionExcel(models.Model):

    archivo = models.FileField(upload_to='excel/')

    fecha_subida = models.DateTimeField(
        auto_now_add=True
    )

    procesado = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.archivo.name