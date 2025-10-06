from rest_framework import serializers
from .models import Producto


# En esta clase definimos como representaremos los datos en json
# y podemos realizar algunas validaciones

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'stock', 'creado_en']

    # Validaciones básicas
    def validate_precio(self, valor):
        if valor <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0")
        return valor