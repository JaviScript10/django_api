from django.shortcuts import render
from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer
# Create your views here.
# en view vamos a exponer las ruta (endpoints)


#viewsets mapea metodos http a acciones en recurso (get,post, put, delete)
class ProductoViewSet(viewsets.ModelViewSet):

    queryset = Producto.objects.all().order_by('-creado_en')
    serializer_class = ProductoSerializer