from rest_framework.routers import DefaultRouter
from .views import ItensTrocaViewSet

router = DefaultRouter()
router.register(r'itens_troca', ItensTrocaViewSet)

urlpatterns = router.urls
