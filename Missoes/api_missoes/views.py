from rest_framework.viewsets import ModelViewSet
from .models import Missoes
from .serializers import MissoesSerializer

class MissoesViewSet(ModelViewSet):
    queryset = Missoes.objects.all()
    serializer_class = MissoesSerializer