from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from .models import Camion
from .forms import CamionForm


def lista_camiones(request):

    busqueda = request.GET.get(
        'buscar',
        ''
    )

    camiones = Camion.objects.all()

    if busqueda:

        camiones = camiones.filter(
            ficha__icontains=busqueda
        ) | Camion.objects.filter(
            placa__icontains=busqueda
        )

    camiones = camiones.order_by(
        'ficha'
    )

    return render(
        request,
        'camiones/lista.html',
        {
            'camiones': camiones,
            'busqueda': busqueda,
        }
    )


def crear_camion(request):

    if request.method == 'POST':

        form = CamionForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                '/camiones/'
            )

    else:

        form = CamionForm()

    return render(
        request,
        'camiones/formulario.html',
        {
            'form': form,
            'titulo': 'Nuevo Camión'
        }
    )


def editar_camion(request, pk):

    camion = get_object_or_404(
        Camion,
        pk=pk
    )

    if request.method == 'POST':

        form = CamionForm(
            request.POST,
            instance=camion
        )

        if form.is_valid():

            form.save()

            return redirect(
                '/camiones/'
            )

    else:

        form = CamionForm(
            instance=camion
        )

    return render(
        request,
        'camiones/formulario.html',
        {
            'form': form,
            'titulo': 'Editar Camión'
        }
    )


def eliminar_camion(request, pk):

    camion = get_object_or_404(
        Camion,
        pk=pk
    )

    camion.delete()

    return redirect(
        '/camiones/'
    )