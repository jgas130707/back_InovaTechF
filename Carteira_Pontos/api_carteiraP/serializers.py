from rest_framework import serializers
from .models import CarteiraPonto

class CarteiraPontoSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = CarteiraPonto
        fields = '__all__'