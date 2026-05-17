from rest_framework.viewsets import ModelViewSet
from .models import PontosColeta
from .serializers import PontosColetaSerializer

class PontosColetaViewSet(ModelViewSet):
    queryset = PontosColeta.objects.all()
    serializer_class = PontosColetaSerializer