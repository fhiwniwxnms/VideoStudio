from rest_framework.routers import DefaultRouter
from .views import ServiceViewSet, ProjectViewSet

router = DefaultRouter()

router.register('services', ServiceViewSet, basename='service')
router.register('projects', ProjectViewSet, basename='project')

urlpatterns = router.urls