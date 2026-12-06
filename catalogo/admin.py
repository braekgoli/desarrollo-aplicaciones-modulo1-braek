from django.contrib import admin
from .models import Videojuego

# Registro del modelo Videojuego en el Django Admin con vista detallada
class VideojuegoAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'plataforma', 'categoria', 'disponible', 'fecha_creacion')
    search_fields = ('titulo', 'categoria')
    list_filter = ('plataforma', 'categoria', 'disponible')

admin.site.register(Videojuego, VideojuegoAdmin)