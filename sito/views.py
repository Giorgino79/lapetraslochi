from django.shortcuts import render

from .contenuti import CONTATTI, CREDITI_FOTO, SERVIZI


def home(request):
    return render(request, "sito/home.html", {
        "servizi": SERVIZI,
        "contatti": CONTATTI,
        "crediti": CREDITI_FOTO,
    })
