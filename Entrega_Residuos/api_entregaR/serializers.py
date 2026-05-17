from rest_framework import serializers
from .models import EntregaResiduo 

class EntregaResiduoSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = EntregaResiduo
        fields = '__all__'