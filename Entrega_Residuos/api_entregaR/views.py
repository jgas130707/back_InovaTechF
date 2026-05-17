from rest_framework.viewsets import ModelViewSet
from .models import EntregaResiduo
from .serializers import EntregaResiduoSerializer

class EntregaResiduoViewSet(ModelViewSet):
    queryset = EntregaResiduo.objects.all()
    serializer_class = EntregaResiduoSerializer