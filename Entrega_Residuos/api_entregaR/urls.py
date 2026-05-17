from rest_framework.routers import DefaultRouter
from .views import EntregaResiduoViewSet

router = DefaultRouter()
router.register(r'entregas_residuo', EntregaResiduoViewSet)

urlpatterns = router.urls
