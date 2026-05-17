from rest_framework.routers import DefaultRouter
from .views import ParceirosViewSet

router = DefaultRouter()
router.register(r'parceiros', ParceirosViewSet)

urlpatterns = router.urls
