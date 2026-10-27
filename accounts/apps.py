from django.apps import AppConfig

class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
    verbose_name = 'perfiles'

    # Carga el archivo signals.py automáticamente al iniciar la aplicación (Video 3)
    def ready(self):
        import accounts.signals