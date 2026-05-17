from rest_framework.viewsets import ModelViewSet
from .models import Troca
from .serializers import TrocaSerializer

class TrocaViewSet(ModelViewSet):
    queryset = Troca.objects.all()
    serializer_class = TrocaSerializer