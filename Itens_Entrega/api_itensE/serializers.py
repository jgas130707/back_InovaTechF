from rest_framework import serializers
from .models import ItensEntrega 

class ItensEntregaSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = ItensEntrega
        fields = '__all__'