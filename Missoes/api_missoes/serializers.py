from rest_framework import serializers
from .models import Missoes 

class MissoesSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Missoes
        fields = '__all__'