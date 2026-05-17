from rest_framework.viewsets import ModelViewSet
from .models import ItensEntrega
from .serializers import ItensEntregaSerializer

class ItensEntregaViewSet(ModelViewSet):
    queryset = ItensEntrega.objects.all()
    serializer_class = ItensEntregaSerializer