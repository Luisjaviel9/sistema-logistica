from django.shortcuts import redirect
from django.contrib import messages

from .services import sincronizar_rutas


def sincronizar_rutas_view(request):

    total = sincronizar_rutas()

    messages.success(
        request,
        f"Se sincronizaron {total} rutas correctamente."
    )

    return redirect("/admin/rutas/ruta/")