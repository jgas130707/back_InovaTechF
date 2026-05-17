from rest_framework.routers import DefaultRouter
from .views import RecompensasViewSet

router = DefaultRouter()
router.register(r'recompensas', RecompensasViewSet)

urlpatterns = router.urls
