from django.contrib import admin
from .models import (Rol, Usuario, Categoria, Proveedor, Producto,
                     Cliente, Venta, DetalleVenta, Compra, DetalleCompra,
                     FlujoCaja, Mensaje)

admin.site.register(Rol)
admin.site.register(Usuario)
admin.site.register(Categoria)
admin.site.register(Proveedor)
admin.site.register(Producto)
admin.site.register(Cliente)
admin.site.register(Venta)
admin.site.register(DetalleVenta)
admin.site.register(Compra)
admin.site.register(DetalleCompra)
admin.site.register(FlujoCaja)
admin.site.register(Mensaje)
