from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models
from django.utils import timezone
from decimal import Decimal


class Rol(models.Model):
    tipo = models.CharField(max_length=50)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'roles'

    def __str__(self):
        return self.tipo


class UsuarioManager(BaseUserManager):
    def create_user(self, correo, password=None, **extra_fields):
        if not correo:
            raise ValueError('El correo es obligatorio')
        correo = self.normalize_email(correo)
        user = self.model(correo=correo, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, correo, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(correo, password, **extra_fields)


class Usuario(AbstractBaseUser, PermissionsMixin):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True, max_length=100)
    rol = models.ForeignKey(Rol, on_delete=models.PROTECT, null=True, blank=True)
    activo = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = 'correo'
    REQUIRED_FIELDS = ['nombre']

    objects = UsuarioManager()

    class Meta:
        db_table = 'usuarios'

    def __str__(self):
        return self.nombre

    @property
    def rol_tipo(self):
        return self.rol.tipo if self.rol else ''


class Categoria(models.Model):
    tipo_categoria = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'categorias'

    def __str__(self):
        return self.tipo_categoria


class Proveedor(models.Model):
    razon_social = models.CharField(max_length=100)
    identificacion = models.IntegerField(unique=True)
    direccion = models.CharField(max_length=150, blank=True)
    correo = models.EmailField(max_length=100, blank=True)
    contacto = models.BigIntegerField(null=True, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'proveedores'

    def __str__(self):
        return self.razon_social


class Producto(models.Model):
    fecha = models.DateField()
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.IntegerField(default=0)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'productos'

    def __str__(self):
        return self.nombre


class Cliente(models.Model):
    empresa = models.CharField(max_length=100)
    nombre = models.CharField(max_length=100)
    identificacion = models.CharField(max_length=20, unique=True)
    contacto = models.CharField(max_length=20, blank=True)
    correo = models.EmailField(unique=True, blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'clientes'

    def __str__(self):
        return f'{self.nombre} - {self.empresa}'


class Venta(models.Model):
    numero_venta = models.CharField(max_length=20, unique=True)
    fecha_venta = models.DateField()
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    tipo_documento = models.CharField(max_length=30)
    forma_pago = models.CharField(max_length=30)
    estado = models.CharField(max_length=30)
    observaciones = models.CharField(max_length=500, blank=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0'))
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'ventas'

    def __str__(self):
        return self.numero_venta

    def calcular_total(self):
        self.total = sum(d.subtotal for d in self.detalles.all() if d.subtotal)
        self.save(update_fields=['total'])


class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'detalle_ventas'

    def save(self, *args, **kwargs):
        self.subtotal = self.precio_unitario * self.cantidad
        super().save(*args, **kwargs)


class Compra(models.Model):
    numero_compra = models.CharField(max_length=30, unique=True)
    fecha_compra = models.DateField()
    fecha_estimada_entrega = models.DateField(null=True, blank=True)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.PROTECT)
    usuario = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    tipo_documento = models.CharField(max_length=30)
    forma_pago = models.CharField(max_length=30)
    estado = models.CharField(max_length=20)
    observaciones = models.CharField(max_length=255, blank=True)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0'))
    activo = models.BooleanField(default=True)

    class Meta:
        db_table = 'compras'

    def __str__(self):
        return self.numero_compra

    def calcular_total(self):
        self.total = sum(d.subtotal for d in self.detalles.all() if d.subtotal)
        self.save(update_fields=['total'])


class DetalleCompra(models.Model):
    compra = models.ForeignKey(Compra, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.IntegerField()
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'detalle_compras'

    def save(self, *args, **kwargs):
        self.subtotal = self.precio_unitario * self.cantidad
        super().save(*args, **kwargs)


class FlujoCaja(models.Model):
    INGRESO = 'INGRESO'
    EGRESO = 'EGRESO'
    TIPO_CHOICES = [(INGRESO, 'Ingreso'), (EGRESO, 'Egreso')]

    fecha = models.DateField()
    tipo_movimiento = models.CharField(max_length=10, choices=TIPO_CHOICES)
    descripcion = models.CharField(max_length=255, blank=True)
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    venta_id = models.IntegerField(null=True, blank=True)
    compra_id = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = 'flujo_caja'

    def __str__(self):
        return f'{self.tipo_movimiento} - {self.monto}'


class Mensaje(models.Model):
    remitente = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='mensajes_enviados')
    destinatario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='mensajes_recibidos')
    asunto = models.CharField(max_length=100)
    contenido = models.CharField(max_length=1000)
    fecha_envio = models.DateTimeField(default=timezone.now)
    leido = models.BooleanField(default=False)

    class Meta:
        db_table = 'mensajes'

    def __str__(self):
        return self.asunto
