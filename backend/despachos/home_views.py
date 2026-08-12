from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Despacho
from .service import generar_despachos


def inicio(request):

    despachos = sorted(
        Despacho.objects.all(),
        key=lambda x: int(x.ruta)
    )

    return render(
        request,
        'home.html',
        {
            'despachos': despachos
        }
    )

def generar_despachos_view(request):

    cantidad = generar_despachos()

    messages.success(
        request,
        f'Se generaron {cantidad} despachos correctamente.'
    )

    return redirect('/')