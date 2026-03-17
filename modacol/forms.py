from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import (Categoria, Cliente, Compra, DetalleCompra, DetalleVenta,
                     FlujoCaja, Mensaje, Producto, Proveedor, Rol, Usuario, Venta)


class LoginForm(AuthenticationForm):
    username = forms.EmailField(label='Correo', widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}))


class RolForm(forms.ModelForm):
    class Meta:
        model = Rol
        fields = ['tipo', 'activo']
        widgets = {'tipo': forms.TextInput(attrs={'class': 'form-control'})}


class UsuarioForm(forms.ModelForm):
    password = forms.CharField(label='Contraseña', widget=forms.PasswordInput(attrs={'class': 'form-control'}), required=False)

    class Meta:
        model = Usuario
        fields = ['nombre', 'correo', 'rol', 'activo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control'}),
            'rol': forms.Select(attrs={'class': 'form-select'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        if self.cleaned_data.get('password'):
            user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['tipo_categoria', 'activo']
        widgets = {'tipo_categoria': forms.TextInput(attrs={'class': 'form-control'})}


class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ['razon_social', 'identificacion', 'direccion', 'correo', 'contacto', 'activo']
        widgets = {f: forms.TextInput(attrs={'class': 'form-control'}) for f in
                   ['razon_social', 'identificacion', 'direccion', 'correo', 'contacto']}


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['fecha', 'nombre', 'descripcion', 'precio_unitario', 'cantidad', 'proveedor', 'activo']
        widgets = {
            'fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'precio_unitario': forms.NumberInput(attrs={'class': 'form-control'}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control'}),
            'proveedor': forms.Select(attrs={'class': 'form-select'}),
        }


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['empresa', 'nombre', 'identificacion', 'contacto', 'correo', 'activo']
        widgets = {f: forms.TextInput(attrs={'class': 'form-control'}) for f in
                   ['empresa', 'nombre', 'identificacion', 'contacto', 'correo']}


class VentaForm(forms.ModelForm):
    class Meta:
        model = Venta
        fields = ['numero_venta', 'fecha_venta', 'cliente', 'tipo_documento', 'forma_pago', 'estado', 'observaciones']
        widgets = {
            'numero_venta': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha_venta': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'tipo_documento': forms.Select(attrs={'class': 'form-select'},
                choices=[('', '---------'), ('FACTURA', 'Factura'), ('BOLETA', 'Boleta'), ('NOTA', 'Nota')]),
            'forma_pago': forms.Select(attrs={'class': 'form-select'},
                choices=[('', '---------'), ('EFECTIVO', 'Efectivo'), ('TRANSFERENCIA', 'Transferencia'), ('CREDITO', 'Crédito')]),
            'estado': forms.Select(attrs={'class': 'form-select'},
                choices=[('', '---------'), ('PENDIENTE', 'Pendiente'), ('COMPLETADA', 'Completada'), ('ANULADA', 'Anulada')]),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class CompraForm(forms.ModelForm):
    class Meta:
        model = Compra
        fields = ['numero_compra', 'fecha_compra', 'fecha_estimada_entrega', 'proveedor',
                  'tipo_documento', 'forma_pago', 'estado', 'observaciones']
        widgets = {
            'numero_compra': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha_compra': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'fecha_estimada_entrega': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'proveedor': forms.Select(attrs={'class': 'form-select'}),
            'tipo_documento': forms.Select(attrs={'class': 'form-select'},
                choices=[('', '---------'), ('FACTURA', 'Factura'), ('ORDEN', 'Orden de Compra')]),
            'forma_pago': forms.Select(attrs={'class': 'form-select'},
                choices=[('', '---------'), ('EFECTIVO', 'Efectivo'), ('TRANSFERENCIA', 'Transferencia'), ('CREDITO', 'Crédito')]),
            'estado': forms.Select(attrs={'class': 'form-select'},
                choices=[('', '---------'), ('PENDIENTE', 'Pendiente'), ('RECIBIDA', 'Recibida'), ('ANULADA', 'Anulada')]),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class FlujoCajaForm(forms.ModelForm):
    class Meta:
        model = FlujoCaja
        fields = ['fecha', 'tipo_movimiento', 'descripcion', 'monto']
        widgets = {
            'fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'tipo_movimiento': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.TextInput(attrs={'class': 'form-control'}),
            'monto': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class MensajeForm(forms.ModelForm):
    class Meta:
        model = Mensaje
        fields = ['destinatario', 'asunto', 'contenido']
        widgets = {
            'destinatario': forms.Select(attrs={'class': 'form-select'}),
            'asunto': forms.TextInput(attrs={'class': 'form-control'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
