from rest_framework import serializers
from .models import Troca

class TrocaSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Troca
        fields = '__all__'