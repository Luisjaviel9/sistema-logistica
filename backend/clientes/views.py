from django.shortcuts import render, redirect
from django.contrib import messages

from geopy.geocoders import Nominatim

import os

from .models import Cliente
from .forms import ImportarBaseClientesForm
from .service import importar_base_clientes


def importar_clientes(request):

    if request.method == 'POST':

        form = ImportarBaseClientesForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            archivo = request.FILES['archivo']

            # Crear la carpeta media si no existe
            os.makedirs(
                'media',
                exist_ok=True
            )

            ruta_archivo = os.path.join(
                'media',
                archivo.name
            )

            with open(
                ruta_archivo,
                'wb+'
            ) as destino:

                for chunk in archivo.chunks():
                    destino.write(chunk)

            total = importar_base_clientes(
                ruta_archivo
            )

            messages.success(
                request,
                f'Se importaron {total} clientes correctamente.'
            )

            return redirect('/')

    else:

        form = ImportarBaseClientesForm()

    return render(
        request,
        'clientes/importar.html',
        {
            'form': form
        }
    )


def actualizar_coordenadas(request):

    geolocator = Nominatim(
        user_agent='sistema_despachos'
    )

    actualizados = 0

    clientes = Cliente.objects.filter(
        latitud__isnull=True
    )

    for cliente in clientes:

        direccion = (
            f'{cliente.direccion}, '
            f'{cliente.municipio}, '
            f'{cliente.provincia}, '
            f'Republica Dominicana'
        )

        try:

            ubicacion = geolocator.geocode(
                direccion,
                timeout=10
            )

            if ubicacion:

                cliente.latitud = ubicacion.latitude
                cliente.longitud = ubicacion.longitude

                cliente.save()

                actualizados += 1

                print(
                    f'OK: {cliente.nombre}'
                )

            else:

                print(
                    f'No encontrado: {cliente.nombre}'
                )

        except Exception as e:

            print(
                f'Error {cliente.nombre}: {e}'
            )

    messages.success(
        request,
        f'Se actualizaron {actualizados} clientes.'
    )

    return redirect('/')