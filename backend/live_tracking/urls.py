
from rest_framework.routers import DefaultRouter
from .views import GPSLocationViewSet

router = DefaultRouter()
router.register("gps", GPSLocationViewSet, basename="gps-location")

urlpatterns = router.urls
