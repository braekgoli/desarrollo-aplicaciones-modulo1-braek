from rest_framework import viewsets
from .models import Videojuego
from .serializers import VideojuegoSerializer

# ViewSet que genera automáticamente las operaciones CRUD completas de la API REST:
# GET (listar/detalle), POST (crear), PUT/PATCH (actualizar) y DELETE (eliminar)
class VideojuegoViewSet(viewsets.ModelViewSet):
    queryset = Videojuego.objects.all()
    serializer_class = VideojuegoSerializer