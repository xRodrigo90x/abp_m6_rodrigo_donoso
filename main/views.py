from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .datos import PRODUCTOS


# Create your views here.


def index(request):
    return render(request,'index.html')

@login_required
def productos(request):
    return render(request, 'productos.html', {'productos':PRODUCTOS})


def servicios(request):
    return render(request, 'servicios.html')