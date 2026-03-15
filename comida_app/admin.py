

from django.contrib import admin
from .models import Ingrediente, Sandwich, Pedido, DetallePedido, Cliente


@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'categoria', 'precio']
    list_filter = ['categoria']
    search_fields = ['nombre']
    ordering = ['categoria', 'nombre']
    list_editable = ['precio']  # editar precio directo desde la lista


@admin.register(Sandwich)
class SandwichAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio_base', 'tipo', 'imagen']
    list_filter = ['tipo']
    search_fields = ['nombre']
    ordering = ['tipo', 'nombre']
    list_editable = ['precio_base', 'tipo']
    filter_horizontal = ['ingredientes']  # selector bonito para ingredientes


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'telefono', 'email', 'direccion']
    search_fields = ['nombre', 'email', 'telefono']


class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 0
    readonly_fields = ['precio_unitario', 'total_por_fila']


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'fecha_hora', 'total', 'confirmado']
    readonly_fields = ['created_at', 'total']
    inlines = [DetallePedidoInline]

    def fecha_hora(self, obj):
        from django.utils.timezone import localtime
        return localtime(obj.created_at).strftime('%d/%m/%Y %H:%M') + ' hrs'
    fecha_hora.short_description = '📅 Fecha y Hora'


@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ['pedido', 'sandwich', 'cantidad', 'total_por_fila', 'fecha_hora']  
    filter_horizontal = ['extras', 'vegetales', 'salsas']

    def fecha_hora(self, obj):
        from django.utils.timezone import localtime
        return localtime(obj.pedido.created_at).strftime('%d/%m/%Y %H:%M') + ' hrs'
    fecha_hora.short_description = '📅 Fecha y Hora'