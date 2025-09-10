from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from .models import *

def barrios(request):
    listabarrios = Barrios.objects.all()
    # print(listabarrios)
    strBarrios = "<ul>\n"
    for barrio in listabarrios:
        strBarrios += "<li>" + barrio.name + "</li>"
    strBarrios += "</ul>"
    return HttpResponse ('<center>aqui muestra los barrios</center><br>' + strBarrios)

def barriosApi(request):
    listabarrios = Departamentos.objects.all()
    listaFinal = []
    for barrio in listabarrios:
        dictbarrio = {
            'name': barrio.name,
        }
        listaFinal.append(dictbarrio)
    dataJson = {
        'data': listaFinal
    }
    return JsonResponse(dataJson)


def index(request):
    listabarrios = Barrios.objects.all()
    listacomunas = Comunas.objects.all()
    listafuentes_llegada = Fuentes_llegada.objects.all()
    listagrupotrabajo = Grupo_trabajo.objects.all()
    listapaises = Paises.objects.all()
    listatipoasociados = Tipo_asociado.objects.all()
    listatituloformacion = Titulos_formacion.objects.all()
    context = {
        'barrios'           :   listabarrios,
        'comunas'           :   listacomunas, 
        'fuentes_llegada'   :   listafuentes_llegada,
        'grupotrabajo'      :   listagrupotrabajo, 
        'paises'            :   listapaises, 
        'tipoasociado'      :   listatipoasociados, 
        'tituloformacion'   :   listatituloformacion, 
    }

    return render(request, 'index.html', context)