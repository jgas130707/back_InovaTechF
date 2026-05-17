from rest_framework import serializers
from .models import MissoesUsuario 

class MissoesUsuarioSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = MissoesUsuario
        fields = '__all__'