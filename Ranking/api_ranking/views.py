from rest_framework.viewsets import ModelViewSet
from .models import Ranking
from .serializers import RankingSerializer

class RankingViewSet(ModelViewSet):
    queryset = Ranking.objects.all()
    serializer_class = RankingSerializer