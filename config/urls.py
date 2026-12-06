from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

# Rutas principales del proyecto Backend (Módulo I + Módulo II)
urlpatterns = [
    # Panel administrativo y rutas de plantillas del Módulo I
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('django.contrib.auth.urls')),

    # Rutas de la API REST del Módulo II (CRUD de Videojuegos en JSON)
    path('api/v1/', include('catalogo.urls')),

    # Documentación automática e interactiva de la API (OpenAPI / Swagger UI)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]