from rest_framework.routers import DefaultRouter
from .api_views import (
    EventViewSet,
    OrganizationViewSet,
    RegistrationViewSet
)

router = DefaultRouter()

router.register(
    r'events',
    EventViewSet,
    basename='events'
)

router.register(
    r'organizations',
    OrganizationViewSet,
    basename='organizations'
)

router.register(
    r'registrations',
    RegistrationViewSet,
    basename='registrations'
)

urlpatterns = router.urls