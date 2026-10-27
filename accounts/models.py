from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save

# Modelo de Perfil de Usuario conectado 1 a 1 con la tabla User de Django (Video 3)
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='Usuario')
    image = models.ImageField(default='users/usuario_defecto.jpg', upload_to='users/', verbose_name='Imagen de perfil')
    address = models.CharField(max_length=150, null=True, blank=True, verbose_name='Dirección')
    location = models.CharField(max_length=150, null=True, blank=True, verbose_name='Localidad')
    telephone = models.CharField(max_length=50, null=True, blank=True, verbose_name='Teléfono')

    class Meta:
        verbose_name = 'perfil'
        verbose_name_plural = 'perfiles'
        ordering = ['-id']

    def __str__(self):
        return self.user.username

# Señal que crea el perfil automáticamente cuando se crea un usuario nuevo
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

# Señal que guarda el perfil automáticamente cuando se actualiza el usuario
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

# Conectamos las funciones con el evento post_save del modelo User
post_save.connect(create_user_profile, sender=User)
post_save.connect(save_user_profile, sender=User)