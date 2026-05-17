from rest_framework.routers import DefaultRouter
from .views import ItensEntregaViewSet

router = DefaultRouter()
router.register(r'itens_entrega', ItensEntregaViewSet)

urlpatterns = router.urls
