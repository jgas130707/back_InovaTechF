from rest_framework.viewsets import ModelViewSet
from .models import Residuo
from .serializers import ResiduoSerializer

class ResiduoViewSet(ModelViewSet):
    queryset = Residuo.objects.all()
    serializer_class = ResiduoSerializer