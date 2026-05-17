from rest_framework import serializers
from .models import Parceiros

class ParceirosSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Parceiros
        fields = '__all__'