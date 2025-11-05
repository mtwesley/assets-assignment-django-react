from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegionViewSet, UserViewSet, AssetViewSet

router = DefaultRouter()
router.register(r'regions', RegionViewSet)
router.register(r'users', UserViewSet)
router.register(r'assets', AssetViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
