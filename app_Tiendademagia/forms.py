# app_Tiendademagia/forms.py (Completo)

from django import forms
from .models import Producto, Proveedor # Importar ambos modelos

# Formulario para Productos (Existente)
class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = [
            'Nombre', 
            'Tipo_de_producto', 
            'Precio', 
            'Stock', 
            'Descripcion', 
            'URL_imagen', 
            'proveedor'
        ]
        widgets = {
            'Descripcion': forms.Textarea(attrs={'rows': 4}),
        }

# Formulario para Proveedores (NUEVO)
class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = [
            'Nombre', 
            'Contacto_Principal', 
            'Tipo_Suministro', 
            'Direccion', 
            'Telefono_Contacto', 
            'icono'
        ]
        widgets = {
            'Direccion': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Dirección completa, incluyendo País/Reino.'}),
        }