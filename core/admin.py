from django.contrib import admin
from .models import Proyect

class ProjectAdmin(admin.ModelAdmin):
    readonly_fields = ('created', 'updated')

admin.site.register(Proyect, ProjectAdmin)

