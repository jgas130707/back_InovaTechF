from rest_framework.routers import DefaultRouter
from .views import PontosColetaViewSet

router = DefaultRouter()
router.register(r'pontos-coleta', PontosColetaViewSet)

urlpatterns = router.urls
