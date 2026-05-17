from rest_framework.routers import DefaultRouter
from .views import ResiduoViewSet

router = DefaultRouter()
router.register(r'residuos', ResiduoViewSet)

urlpatterns = router.urls
