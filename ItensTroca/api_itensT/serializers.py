from rest_framework import serializers
from .models import ItensTroca 

class ItensTrocaSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = ItensTroca
        fields = '__all__'