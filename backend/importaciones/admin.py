from django.contrib import admin, messages
from .models import ImportacionExcel

import pandas as pd
from decimal import Decimal
from datetime import date

from clientes.models import Cliente
from pedidos.models import Pedido


@admin.action(description="Procesar Excel")
def procesar_excel(modeladmin, request, queryset):

    for importacion in queryset:

        if importacion.procesado:
            continue

        archivo = importacion.archivo.path

        df = pd.read_excel(archivo)

        # Convertir nombres de columnas a minúsculas
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
        )

        print("Columnas encontradas:", df.columns.tolist())

        for _, fila in df.iterrows():

            # Saltar filas incompletas
            if pd.isna(fila['pedido']) or pd.isna(fila['ruta']):
                continue

            nombre_cliente = str(fila['clientes']).strip()

            # Procesar orden correctamente
            orden = None

            if pd.notna(fila['orden']):

                valor_orden = str(fila['orden']).strip()

                if valor_orden and valor_orden != '(blank)':

                    orden = int(float(valor_orden))

            # Buscar cliente existente
            cliente = Cliente.objects.filter(
                nombre=nombre_cliente
            ).first()

            # Crear cliente si no existe
            if not cliente:

                codigo = f"AUTO{int(fila['pedido'])}"

                contador = 1
                codigo_original = codigo

                while Cliente.objects.filter(codigo=codigo).exists():
                    codigo = f"{codigo_original}_{contador}"
                    contador += 1

                cliente = Cliente.objects.create(
                    codigo=codigo[:20],
                    nombre=nombre_cliente,
                    ruta=int(fila['ruta']),
                    provincia='SIN DEFINIR',
                    activo=True
                )

            Pedido.objects.get_or_create(
                numero_pedido=int(fila['pedido']),
                defaults={

                    # Temporal, lo eliminaremos después
                    'numero_ruta': int(fila['ruta']),

                    # Ruta real
                    'ruta': int(fila['ruta']),

                    # Camión
                    'camion': str(fila['camion']),

                    'cliente': cliente,

                    'orden_entrega': orden,

                    'libras_programadas': Decimal(
                        str(fila['libras'])
                    ),

                    'fecha': date.today()
                }
            )

        importacion.procesado = True
        importacion.save()

    messages.success(
        request,
        "Excel procesado correctamente."
    )


@admin.register(ImportacionExcel)
class ImportacionExcelAdmin(admin.ModelAdmin):

    list_display = (
        'archivo',
        'fecha_subida',
        'procesado'
    )

    list_filter = ('procesado',)

    actions = [procesar_excel]