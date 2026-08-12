from django import forms

from .models import Camion


class CamionForm(forms.ModelForm):

    class Meta:

        model = Camion

        fields = [
            'ficha',
            'placa',
            'descripcion',
            'capacidad_libras',
            'nivel_maximo',
            'disponible',
            'activo',
        ]