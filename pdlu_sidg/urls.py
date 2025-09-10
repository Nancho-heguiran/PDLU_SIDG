from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from inicio.views import barrios, barriosApi, index

def holamundo(request):
    print(request.headers)
    return HttpResponse ('<h1> Hola Mundo Django </h1>')

urlpatterns = [
    path('inicio/', index ), 
    
    path('holamundo/', holamundo), 
    path('admin/', admin.site.urls),
    path('barrios/', barrios),
    path('barrios/api/', barriosApi ),
    
    # path('', include('inicio.urls'))    
]