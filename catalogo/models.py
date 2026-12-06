from django.db import models

# Modelo de Base de Datos para el catálogo de videojuegos PS5 (Módulo II)
class Videojuego(models.Model):
    titulo = models.CharField(max_length=200, verbose_name='Título del juego')
    plataforma = models.CharField(max_length=50, default='PS5', verbose_name='Plataforma')
    categoria = models.CharField(max_length=100, verbose_name='Categoría')
    imagen = models.URLField(max_length=500, blank=True, null=True, verbose_name='URL de Portada')
    sinopsis = models.TextField(blank=True, verbose_name='Sinopsis')
    disponible = models.BooleanField(default=True, verbose_name='Disponible')
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de registro')

    class Meta:
        verbose_name = 'videojuego'
        verbose_name_plural = 'videojuegos'
        ordering = ['-id']  # Muestra primero los juegos registrados más recientemente

    def __str__(self):
        return f"{self.titulo} ({self.plataforma})"