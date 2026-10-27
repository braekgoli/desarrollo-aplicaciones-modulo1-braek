from django.contrib.auth.models import Group
from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import Profile

# Escucha cuando se guarda un perfil nuevo y le asigna el rol 'Usuario' por defecto (Video 3)
@receiver(post_save, sender=Profile)
def add_user_to_default_group(sender, instance, created, **kwargs):
    if created:
        try:
            # Buscamos si ya existe el grupo/rol 'Usuario'
            grupo_usuario = Group.objects.get(name='Usuario')
        except Group.DoesNotExist:
            # Si no existe, creamos los grupos de roles que pide el profesor
            grupo_usuario = Group.objects.create(name='Usuario')
            Group.objects.get_or_create(name='Gestor')
            Group.objects.get_or_create(name='Administrador')

        # Agregamos el usuario recién registrado al grupo 'Usuario'
        instance.user.groups.add(grupo_usuario)