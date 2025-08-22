from .models import Products
from rest_framework import serializers


class ProductSerializer(serializers.ModelSerializer):
    price = serializers.DecimalField(max_digits=10, decimal_places=3, coerce_to_string=False)
    class Meta:
        model = Products
        fields = '__all__'