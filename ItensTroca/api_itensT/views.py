from rest_framework.viewsets import ModelViewSet
from .models import ItensTroca
from .serializers import ItensTrocaSerializer

class ItensTrocaViewSet(ModelViewSet):
    queryset = ItensTroca.objects.all()
    serializer_class = ItensTrocaSerializer