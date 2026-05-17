from rest_framework.viewsets import ModelViewSet
from .models import Parceiros
from .serializers import ParceirosSerializer

class ParceirosViewSet(ModelViewSet):
    queryset = Parceiros.objects.all()
    serializer_class = ParceirosSerializer