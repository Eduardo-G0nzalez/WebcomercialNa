from django.contrib import admin
from .models import Producto, Especificacion
from .models import Mensaje

# Register your models here.

class EspecificacionInline(admin.TabularInline):
    model = Especificacion
    extra = 1
    fields = ("orden", "atributo", "valor")
    ordering = ("orden",)

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "marca", "categoria", "sub_arriendo")
    inlines = [EspecificacionInline]

@admin.register(Especificacion)
class EspecificacionAdmin(admin.ModelAdmin):
    list_display = ("producto", "orden", "atributo", "valor")
    list_editable = ("orden",)
    ordering = ("producto", "orden")

@admin.register(Mensaje)
class MensajeAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'asunto', 'fecha')
    search_fields = ('nombre', 'email', 'asunto')
    list_filter = ('fecha',)
    readonly_fields = ('fecha',)
