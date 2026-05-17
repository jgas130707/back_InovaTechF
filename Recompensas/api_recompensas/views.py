from rest_framework.viewsets import ModelViewSet
from .models import Recompensas
from .serializers import RecompensasSerializer

class RecompensasViewSet(ModelViewSet):
    queryset = Recompensas.objects.all()
    serializer_class = RecompensasSerializer