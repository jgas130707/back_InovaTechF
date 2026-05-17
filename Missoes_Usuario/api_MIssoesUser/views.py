from rest_framework.viewsets import ModelViewSet
from .models import MissoesUsuario
from .serializers import MissoesUsuarioSerializer

class MissoesUsuarioViewSet(ModelViewSet):
    queryset = MissoesUsuario.objects.all()
    serializer_class = MissoesUsuarioSerializer