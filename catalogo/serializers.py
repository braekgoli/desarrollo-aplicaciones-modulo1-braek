from rest_framework import serializers
from .models import Videojuego

# Serializador que traduce el modelo Videojuego a formato JSON para la API REST
class VideojuegoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Videojuego
        # Expone todos los campos del modelo en la API
        fields = '__all__'

    # Validación de seguridad a nivel de datos para evitar títulos vacíos o demasiado cortos
    def validate_titulo(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("El título del videojuego debe tener al menos 2 caracteres.")
        return value