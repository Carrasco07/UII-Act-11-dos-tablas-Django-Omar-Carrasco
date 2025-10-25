from django.db import models

# Modelo para la tabla Proveedor
class Proveedor(models.Model):
    # Proveedor_id es el campo 'id' automático de Django
    Nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre del Proveedor")
    Contacto_Principal = models.CharField(max_length=100)
    Tipo_Suministro = models.CharField(max_length=50, help_text="Ej: Pociones, Varitas, Libros")
    Direccion = models.TextField(blank=True, null=True)
    Telefono_Contacto = models.CharField(max_length=15)
    # Campo para la imagen/icono
    icono = models.ImageField(
        upload_to='iconos_proveedores/', 
        blank=True, 
        null=True, 
        verbose_name="Icono/Logo"
    )

    def __str__(self):
        return self.Nombre
    
    class Meta:
        verbose_name = "Proveedor Mágico"
        verbose_name_plural = "Proveedores Mágicos"

# Modelo para la tabla Productos
class Producto(models.Model):
    # Producto_id es el campo 'id' automático de Django
    Nombre = models.CharField(max_length=150, unique=True)
    Tipo_de_producto = models.CharField(max_length=50, help_text="Ej: Varita, Ingrediente, Amuleto")
    Precio = models.DecimalField(max_digits=10, decimal_places=2)
    Stock = models.IntegerField(default=0, verbose_name="Existencias")
    Descripcion = models.TextField()
    
    # URL_imagen: Usaremos ImageField para la imagen del producto
    URL_imagen = models.ImageField(
        upload_to='img_productos/', 
        blank=True, 
        null=True, 
        verbose_name="Imagen del Producto"
    )

    # RELACIÓN: Clave Foránea a Proveedor
    proveedor = models.ForeignKey(
        Proveedor, 
        on_delete=models.CASCADE, 
        related_name='productos_suministrados',
        verbose_name="Proveedor"
    )

    def __str__(self):
        return f"{self.Nombre} (${self.Precio})"

    class Meta:
        verbose_name = "Producto Mágico"
        verbose_name_plural = "Productos Mágicos"
        ordering = ['Nombre']