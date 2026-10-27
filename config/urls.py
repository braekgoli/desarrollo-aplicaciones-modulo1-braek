from django.contrib import admin
from django.urls import path, include

# Rutas principales del proyecto Backend (Punto B.5 y B.6)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    # Rutas nativas de Django para manejo de sesión (/accounts/login/, etc.)
    path('accounts/', include('django.contrib.auth.urls')),
]