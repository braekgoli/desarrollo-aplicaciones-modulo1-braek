# 1. Imagen base ligera de Python sobre Linux
FROM python:3.11-slim

# 2. Variables de entorno para optimizar Python dentro del contenedor
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 3. Directorio de trabajo dentro del contenedor
WORKDIR /app

# 4. Copiamos e instalamos las dependencias del proyecto (Django, Pillow, Crispy)
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiamos el código fuente del proyecto al contenedor
COPY . /app/

# 6. Exponemos el puerto 8000 por donde correrá Django
EXPOSE 8000

# 7. Comando por defecto para levantar el servidor de desarrollo
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]