from rest_framework.routers import DefaultRouter
from .views import MissoesViewSet

router = DefaultRouter()
router.register(r'missoes', MissoesViewSet)

urlpatterns = router.urls
