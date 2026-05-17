from rest_framework.routers import DefaultRouter
from .views import MissoesUsuarioViewSet

router = DefaultRouter()
router.register(r'missoes_usuario', MissoesUsuarioViewSet)

urlpatterns = router.urls
