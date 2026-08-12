from django.shortcuts import render, redirect

from .forms import ImportacionExcelForm
from .service import procesar_excel


def subir_excel(request):

    if request.method == 'POST':

        form = ImportacionExcelForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            importacion = form.save()

            procesar_excel(importacion)

            return redirect('/')

    else:

        form = ImportacionExcelForm()

    return render(
        request,
        'importaciones/subir_excel.html',
        {
            'form': form
        }
    )