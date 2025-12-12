from django.contrib import admin

from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
	list_display = ("nombre", "categoria", "precio", "fecha_creacion")
	list_filter = ("categoria", "fecha_creacion")
	search_fields = ("nombre", "descripcion", "categoria")
	ordering = ("-fecha_creacion",)


admin.site.site_header = "Mi Tienda • Administración"
admin.site.site_title = "Mi Tienda Admin"
admin.site.index_title = "Panel de administración"
