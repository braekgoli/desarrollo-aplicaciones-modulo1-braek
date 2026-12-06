from django.urls import path, include
from rest_framework import routers
from .views import VideojuegoViewSet

# Router automático de DRF que construye los endpoints REST para el modelo Videojuego
router = routers.DefaultRouter()
router.register(r'videojuegos', VideojuegoViewSet, basename='videojuegos')

urlpatterns = [
    path('', include(router.urls)),
]