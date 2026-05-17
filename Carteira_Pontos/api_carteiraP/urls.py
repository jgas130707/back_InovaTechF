from rest_framework.routers import DefaultRouter
from .views import CarteiraPontoViewSet

router = DefaultRouter()
router.register(r'carteira_ponto', CarteiraPontoViewSet)

urlpatterns = router.urls       