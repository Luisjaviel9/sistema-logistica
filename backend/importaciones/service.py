import pandas as pd

from decimal import Decimal
from datetime import date

from clientes.models import Cliente
from pedidos.models import Pedido


def procesar_excel(importacion):

    if importacion.procesado:
        return

    archivo = importacion.archivo.path

    df = pd.read_excel(archivo)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
    )

    print(
        "Columnas encontradas:",
        df.columns.tolist()
    )

    columnas_requeridas = [
        'cliente',
        'pedido',
        'peso bruto'
    ]

    for columna in columnas_requeridas:

        if columna not in df.columns:

            raise Exception(
                f'No existe la columna "{columna}". '
                f'Columnas encontradas: {df.columns.tolist()}'
            )

    for _, fila in df.iterrows():

        # Validar datos obligatorios
        if (
            pd.isna(fila['pedido'])
            or pd.isna(fila['cliente'])
        ):
            continue

        nombre_cliente = str(
            fila['cliente']
        ).strip()

        # Buscar el cliente en la base permanente
        cliente = Cliente.objects.filter(
            nombre=nombre_cliente
        ).first()

        # Si el cliente no existe, lo ignoramos
        if not cliente:

            print(
                f"Cliente no encontrado: {nombre_cliente}"
            )

            continue

        # Crear o actualizar el pedido
        Pedido.objects.update_or_create(

            numero_pedido=int(
                fila['pedido']
            ),

            defaults={

                'numero_ruta': cliente.ruta,

                'ruta': cliente.ruta,

                'cliente': cliente,

                'orden_entrega': cliente.orden_entrega,

                'libras_programadas': Decimal(
                    str(fila['peso bruto'])
                ),

                'fecha': date.today(),

                'despacho': None

            }

        )

    importacion.procesado = True
    importacion.save()