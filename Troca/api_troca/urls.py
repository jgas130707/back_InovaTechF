from rest_framework.routers import DefaultRouter
from .views import TrocaViewSet

router = DefaultRouter()
router.register(r'troca', TrocaViewSet)

urlpatterns = router.urls
