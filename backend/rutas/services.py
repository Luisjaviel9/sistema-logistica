from clientes.models import Cliente
from .models import Ruta


def sincronizar_rutas():

    rutas = Cliente.objects.values_list(
        "ruta",
        flat=True
    ).distinct()

    creadas = 0

    for numero in rutas:

        if numero is None:
            continue

        _, creada = Ruta.objects.get_or_create(

            numero=numero,

            defaults={

                "zona": f"Ruta {numero}",

                "tipo": "NORMAL",

                "permite_dividir": False,

                "permite_balanceo": True,

                "max_clientes": 20,

                "max_libras": 7000,

                "prioridad": 1,

            }

        )

        if creada:
            creadas += 1

    return creadas