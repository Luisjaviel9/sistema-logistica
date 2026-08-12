from django import forms

from .models import ImportacionExcel


class ImportacionExcelForm(forms.ModelForm):

    class Meta:

        model = ImportacionExcel

        fields = ['archivo']