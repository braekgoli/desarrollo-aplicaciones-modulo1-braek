from django.contrib import admin
from .models import Profile

# Configuración personalizada del Django Admin para ver usuarios y filtrar por su Rol/Grupo (Video 3)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'address', 'location', 'telephone', 'user_group')
    search_fields = ('location', 'user__username', 'user__groups__name')
    list_filter = ('user__groups', 'location')

    # Muestra en una columna los roles/grupos a los que pertenece cada usuario
    def user_group(self, obj):
        return " - ".join([t.name for t in obj.user.groups.all().order_by('name')])

    user_group.short_description = 'Grupo / Rol'

admin.site.register(Profile, ProfileAdmin)