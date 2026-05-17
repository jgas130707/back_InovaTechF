from rest_framework import serializers
from .models import PontosColeta 

class PontosColetaSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = PontosColeta
        fields = '__all__'