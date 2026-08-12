from django import forms


class ImportarBaseClientesForm(forms.Form):

    archivo = forms.FileField(
        label='Seleccione el Excel de clientes'
    )