# app_Tiendademagia/views.py

from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto, Proveedor # Importar Proveedor
from .forms import ProductoForm, ProveedorForm # Importar ProveedorForm (lo definiremos abajo)

# --- Vistas para PRODUCTOS (Anteriores) ---
def listar_productos(request):
    # ... (código existente de listar_productos) ...
    productos = Producto.objects.all().select_related('proveedor') 
    return render(request, 'listar_productos.html', {'productos': productos})

def detalle_producto(request, producto_id):
    # ... (código existente de detalle_producto) ...
    producto = get_object_or_404(Producto.objects.select_related('proveedor'), id=producto_id)
    return render(request, 'detalle_producto.html', {'producto': producto})

def crear_producto(request):
    # ... (código existente de crear_producto) ...
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:listar_productos')
    else:
        form = ProductoForm()
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': 'Añadir Nuevo Artículo Mágico'})

def editar_producto(request, producto_id):
    # ... (código existente de editar_producto) ...
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:detalle_producto', producto_id=producto.id)
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': f'Editar {producto.Nombre}'})

def borrar_producto(request, producto_id):
    # ... (código existente de borrar_producto) ...
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        producto.delete()
        return redirect('app_Tiendademagia:listar_productos')
    return render(request, 'confirmar_borrar_producto.html', {'producto': producto})


# --- Vistas para PROVEEDORES (NUEVAS) ---

def listar_proveedores(request):
    """Muestra la lista de todos los proveedores."""
    proveedores = Proveedor.objects.all()
    return render(request, 'listar_proveedores.html', {'proveedores': proveedores})

def detalle_proveedor(request, proveedor_id):
    """Muestra el detalle de un proveedor, incluyendo sus productos."""
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    # Usamos related_name='productos_suministrados' definido en models.py
    productos = proveedor.productos_suministrados.all() 
    return render(request, 'detalle_proveedor.html', {'proveedor': proveedor, 'productos': productos})

def crear_proveedor(request):
    """Permite crear un nuevo proveedor."""
    if request.method == 'POST':
        form = ProveedorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:listar_proveedores')
    else:
        form = ProveedorForm()
    return render(request, 'formulario_proveedor.html', {'form': form, 'titulo': 'Registrar Nuevo Proveedor'})

def editar_proveedor(request, proveedor_id):
    """Permite editar un proveedor existente."""
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    if request.method == 'POST':
        form = ProveedorForm(request.POST, request.FILES, instance=proveedor)
        if form.is_valid():
            form.save()
            return redirect('app_Tiendademagia:detalle_proveedor', proveedor_id=proveedor.id)
    else:
        form = ProveedorForm(instance=proveedor)
    return render(request, 'formulario_proveedor.html', {'form': form, 'titulo': f'Editar {proveedor.Nombre}'})

def borrar_proveedor(request, proveedor_id):
    """Permite borrar un proveedor."""
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    # Nota: Si borras un proveedor, todos los productos relacionados se borrarán (on_delete=models.CASCADE)
    if request.method == 'POST':
        proveedor.delete()
        return redirect('app_Tiendademagia:listar_proveedores')
    return render(request, 'confirmar_borrar_proveedor.html', {'proveedor': proveedor})