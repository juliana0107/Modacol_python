from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Categorías
    path('categorias/', views.categoria_list, name='categoria_list'),
    path('categorias/nuevo/', views.categoria_form, name='categoria_new'),
    path('categorias/<int:pk>/editar/', views.categoria_form, name='categoria_edit'),
    path('categorias/<int:pk>/eliminar/', views.categoria_delete, name='categoria_delete'),

    # Proveedores
    path('proveedores/', views.proveedor_list, name='proveedor_list'),
    path('proveedores/nuevo/', views.proveedor_form, name='proveedor_new'),
    path('proveedores/<int:pk>/editar/', views.proveedor_form, name='proveedor_edit'),
    path('proveedores/<int:pk>/eliminar/', views.proveedor_delete, name='proveedor_delete'),

    # Productos
    path('productos/', views.producto_list, name='producto_list'),
    path('productos/nuevo/', views.producto_form, name='producto_new'),
    path('productos/<int:pk>/editar/', views.producto_form, name='producto_edit'),
    path('productos/<int:pk>/eliminar/', views.producto_delete, name='producto_delete'),

    # Clientes
    path('clientes/', views.cliente_list, name='cliente_list'),
    path('clientes/nuevo/', views.cliente_form, name='cliente_new'),
    path('clientes/<int:pk>/editar/', views.cliente_form, name='cliente_edit'),
    path('clientes/<int:pk>/eliminar/', views.cliente_delete, name='cliente_delete'),

    # Ventas
    path('ventas/', views.venta_list, name='venta_list'),
    path('ventas/nuevo/', views.venta_form, name='venta_new'),
    path('ventas/<int:pk>/editar/', views.venta_form, name='venta_edit'),
    path('ventas/<int:pk>/eliminar/', views.venta_delete, name='venta_delete'),

    # Compras
    path('compras/', views.compra_list, name='compra_list'),
    path('compras/nuevo/', views.compra_form, name='compra_new'),
    path('compras/<int:pk>/editar/', views.compra_form, name='compra_edit'),
    path('compras/<int:pk>/eliminar/', views.compra_delete, name='compra_delete'),

    # Flujo de Caja
    path('flujo-caja/', views.flujo_caja_list, name='flujo_caja_list'),
    path('flujo-caja/nuevo/', views.flujo_caja_form, name='flujo_caja_new'),
    path('flujo-caja/<int:pk>/editar/', views.flujo_caja_form, name='flujo_caja_edit'),
    path('flujo-caja/<int:pk>/eliminar/', views.flujo_caja_delete, name='flujo_caja_delete'),

    # Usuarios
    path('usuarios/', views.usuario_list, name='usuario_list'),
    path('usuarios/nuevo/', views.usuario_form, name='usuario_new'),
    path('usuarios/<int:pk>/editar/', views.usuario_form, name='usuario_edit'),
    path('usuarios/<int:pk>/eliminar/', views.usuario_delete, name='usuario_delete'),

    # Roles
    path('roles/', views.rol_list, name='rol_list'),
    path('roles/nuevo/', views.rol_form, name='rol_new'),
    path('roles/<int:pk>/editar/', views.rol_form, name='rol_edit'),
    path('roles/<int:pk>/eliminar/', views.rol_delete, name='rol_delete'),

    # Mensajes
    path('mensajes/', views.mensajes_index, name='mensajes'),
    path('mensajes/<int:pk>/', views.mensaje_leer, name='mensaje_leer'),

    # Perfil
    path('perfil/', views.perfil, name='perfil'),
]
