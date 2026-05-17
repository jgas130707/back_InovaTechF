from rest_framework.viewsets import ModelViewSet
from .models import CarteiraPonto
from .serializers import CarteiraPontoSerializer

class CarteiraPontoViewSet(ModelViewSet):
    queryset = CarteiraPonto.objects.all()
    serializer_class = CarteiraPontoSerializer