from django.contrib import admin
from .models import TipoIdentificacion, Usuarios

class AdminTipoIdentificacion(admin.ModelAdmin):
    list_display = ('nombre', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre',)
    readonly_fields = ('activo', 'fecha_creacion', 'fecha_actualizacion')
    
admin.site.register(TipoIdentificacion, AdminTipoIdentificacion)

class AdminUsuarios(admin.ModelAdmin):
    list_display = ('nombre', 'numero_identificacion','fk_tipo_identificacion', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre', 'numero_identificacion')
    readonly_fields = ('activo', 'fecha_creacion', 'fecha_actualizacion', 'user')
    
admin.site.register(Usuarios, AdminUsuarios)
