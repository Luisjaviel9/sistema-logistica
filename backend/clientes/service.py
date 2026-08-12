import pandas as pd

from .models import Cliente


def importar_base_clientes(ruta_archivo):

    df = pd.read_excel(ruta_archivo)

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
    )

    # Validar columnas obligatorias
    columnas_requeridas = [
        'ruta',
        'orden',
        'cliente',
        'vendedor'
    ]

    for columna in columnas_requeridas:

        if columna not in df.columns:

            raise Exception(
                f'No existe la columna "{columna}". '
                f'Columnas encontradas: {df.columns.tolist()}'
            )

    clientes_procesados = set()

    total = 0

    for _, fila in df.iterrows():

        nombre = str(
            fila['cliente']
        ).strip()

        if not nombre or nombre.lower() == 'nan':
            continue

        if nombre in clientes_procesados:
            continue

        clientes_procesados.add(nombre)

        # Procesar orden
        orden = None

        if pd.notna(fila['orden']):

            valor_orden = str(
                fila['orden']
            ).strip()

            if valor_orden != '(blank)':

                orden = int(
                    float(valor_orden)
                )

        # Procesar ruta
        ruta = None

        if pd.notna(fila['ruta']):

            valor_ruta = str(
                fila['ruta']
            ).strip()

            if valor_ruta != '(blank)':

                ruta = int(
                    float(valor_ruta)
                )

        # Procesar vendedor
        vendedor = ''

        if pd.notna(fila['vendedor']):

            vendedor = str(
                fila['vendedor']
            ).strip()

        Cliente.objects.update_or_create(

            nombre=nombre,

            defaults={

                'codigo': f'CLI{total + 1:05d}',

                'ruta': ruta,

                'orden_entrega': orden,

                'vendedor': vendedor,

                'provincia': 'SIN DEFINIR',

                'activo': True,

            }

        )

        total += 1

    return total