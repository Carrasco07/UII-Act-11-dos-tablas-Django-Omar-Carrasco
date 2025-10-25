# app_Tiendademagia/urls.py

from django.urls import path
from . import views

app_name = 'app_Tiendademagia'

urlpatterns = [
    # --- URLS DE PRODUCTOS ---
    path('', views.listar_productos, name='listar_productos'),
    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
    path('crear/', views.crear_producto, name='crear_producto'), # Ojo: esta es la URL para crear producto (index)
    path('editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('borrar/<int:producto_id>/', views.borrar_producto, name='borrar_producto'),
    
    # --- URLS DE PROVEEDORES (NUEVAS) ---
    path('proveedores/', views.listar_proveedores, name='listar_proveedores'),
    path('proveedor/crear/', views.crear_proveedor, name='crear_proveedor'),
    path('proveedor/<int:proveedor_id>/', views.detalle_proveedor, name='detalle_proveedor'),
    path('proveedor/editar/<int:proveedor_id>/', views.editar_proveedor, name='editar_proveedor'),
    path('proveedor/borrar/<int:proveedor_id>/', views.borrar_proveedor, name='borrar_proveedor'),
]