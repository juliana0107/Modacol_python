from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Sum, Count, Q
from datetime import date

from .models import (Categoria, Cliente, Compra, DetalleCompra, DetalleVenta,
                     FlujoCaja, Mensaje, Producto, Proveedor, Rol, Usuario, Venta)
from .forms import (CategoriaForm, ClienteForm, CompraForm, FlujoCajaForm,
                    MensajeForm, ProductoForm, ProveedorForm, RolForm, UsuarioForm, VentaForm)
from .decorators import role_required, ADMIN, FLUJO, OPERATIVO


# ── DASHBOARD ──────────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    hoy = date.today()
    ventas_hoy = Venta.objects.filter(fecha_venta=hoy, activo=True).count()
    ingresos_mes = Venta.objects.filter(
        fecha_venta__year=hoy.year, fecha_venta__month=hoy.month, activo=True
    ).aggregate(total=Sum('total'))['total'] or 0
    total_clientes = Cliente.objects.filter(activo=True).count()
    productos_stock_bajo = Producto.objects.filter(cantidad__lt=5, activo=True).count()
    total_usuarios = Usuario.objects.filter(activo=True).count()
    total_productos = Producto.objects.filter(activo=True).count()
    total_proveedores = Proveedor.objects.filter(activo=True).count()
    ventas_mes = Venta.objects.filter(
        fecha_venta__year=hoy.year, fecha_venta__month=hoy.month, activo=True
    ).count()
    ultimas_ventas = Venta.objects.filter(activo=True).select_related('cliente').order_by('-fecha_venta')[:10]
    productos_populares = Producto.objects.filter(activo=True).order_by('cantidad')[:10]

    # Chart data: ventas por día del mes actual
    ventas_por_dia = (
        Venta.objects.filter(fecha_venta__year=hoy.year, fecha_venta__month=hoy.month, activo=True)
        .values('fecha_venta').annotate(total_dia=Sum('total')).order_by('fecha_venta')
    )
    chart_labels = [str(v['fecha_venta'].day) for v in ventas_por_dia]
    chart_data = [float(v['total_dia']) for v in ventas_por_dia]

    # Enriquecer ultimas_ventas con nombre del cliente
    for v in ultimas_ventas:
        v.clienteNombre = v.cliente.nombre if v.cliente else '-'

    return render(request, 'dashboard/index.html', {
        'ventasHoy': ventas_hoy,
        'ingresosMes': ingresos_mes,
        'totalClientes': total_clientes,
        'productosStockBajo': productos_stock_bajo,
        'totalUsuarios': total_usuarios,
        'totalProductos': total_productos,
        'totalProveedores': total_proveedores,
        'ventasMes': ventas_mes,
        'ultimasVentas': ultimas_ventas,
        'productosPopulares': productos_populares,
        'chartLabels': chart_labels,
        'chartData': chart_data,
    })


# ── CATEGORÍAS ─────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN, FLUJO)
def categoria_list(request):
    q = request.GET.get('q', '')
    qs = Categoria.objects.filter(activo=True)
    if q:
        qs = qs.filter(tipo_categoria__icontains=q)
    return render(request, 'categorias/list.html', {'categorias': qs, 'q': q})


@login_required
@role_required(ADMIN, FLUJO)
def categoria_form(request, pk=None):
    obj = get_object_or_404(Categoria, pk=pk) if pk else None
    form = CategoriaForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Categoría guardada correctamente.')
        return redirect('categoria_list')
    return render(request, 'categorias/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN, FLUJO)
def categoria_delete(request, pk):
    obj = get_object_or_404(Categoria, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Categoría eliminada.')
    return redirect('categoria_list')


# ── PROVEEDORES ────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN, OPERATIVO)
def proveedor_list(request):
    q = request.GET.get('q', '')
    qs = Proveedor.objects.filter(activo=True)
    if q:
        qs = qs.filter(Q(razon_social__icontains=q) | Q(correo__icontains=q))
    return render(request, 'proveedores/list.html', {'proveedores': qs, 'q': q})


@login_required
@role_required(ADMIN, OPERATIVO)
def proveedor_form(request, pk=None):
    obj = get_object_or_404(Proveedor, pk=pk) if pk else None
    form = ProveedorForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Proveedor guardado correctamente.')
        return redirect('proveedor_list')
    return render(request, 'proveedores/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN, OPERATIVO)
def proveedor_delete(request, pk):
    obj = get_object_or_404(Proveedor, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Proveedor eliminado.')
    return redirect('proveedor_list')


# ── PRODUCTOS ──────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN, OPERATIVO)
def producto_list(request):
    q = request.GET.get('q', '')
    qs = Producto.objects.filter(activo=True).select_related('proveedor')
    if q:
        qs = qs.filter(nombre__icontains=q)
    return render(request, 'productos/list.html', {'productos': qs, 'q': q})


@login_required
@role_required(ADMIN, OPERATIVO)
def producto_form(request, pk=None):
    obj = get_object_or_404(Producto, pk=pk) if pk else None
    form = ProductoForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Producto guardado correctamente.')
        return redirect('producto_list')
    return render(request, 'productos/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN, OPERATIVO)
def producto_delete(request, pk):
    obj = get_object_or_404(Producto, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Producto eliminado.')
    return redirect('producto_list')


# ── CLIENTES ───────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN, OPERATIVO)
def cliente_list(request):
    q = request.GET.get('q', '')
    qs = Cliente.objects.filter(activo=True)
    if q:
        qs = qs.filter(Q(nombre__icontains=q) | Q(empresa__icontains=q))
    return render(request, 'clientes/list.html', {'clientes': qs, 'q': q})


@login_required
@role_required(ADMIN, OPERATIVO)
def cliente_form(request, pk=None):
    obj = get_object_or_404(Cliente, pk=pk) if pk else None
    form = ClienteForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Cliente guardado correctamente.')
        return redirect('cliente_list')
    return render(request, 'clientes/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN, OPERATIVO)
def cliente_delete(request, pk):
    obj = get_object_or_404(Cliente, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Cliente eliminado.')
    return redirect('cliente_list')


# ── VENTAS ─────────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN, FLUJO)
def venta_list(request):
    q = request.GET.get('q', '')
    qs = Venta.objects.filter(activo=True).select_related('cliente', 'usuario')
    if q:
        qs = qs.filter(Q(numero_venta__icontains=q) | Q(cliente__nombre__icontains=q))
    return render(request, 'ventas/list.html', {'ventas': qs, 'q': q})


@login_required
@role_required(ADMIN, FLUJO)
def venta_form(request, pk=None):
    obj = get_object_or_404(Venta, pk=pk) if pk else None
    form = VentaForm(request.POST or None, instance=obj)
    if form.is_valid():
        venta = form.save(commit=False)
        venta.usuario = request.user
        venta.save()
        messages.success(request, 'Venta guardada correctamente.')
        return redirect('venta_list')
    return render(request, 'ventas/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN, FLUJO)
def venta_delete(request, pk):
    obj = get_object_or_404(Venta, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Venta eliminada.')
    return redirect('venta_list')


# ── COMPRAS ────────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN, FLUJO)
def compra_list(request):
    q = request.GET.get('q', '')
    qs = Compra.objects.filter(activo=True).select_related('proveedor', 'usuario')
    if q:
        qs = qs.filter(Q(numero_compra__icontains=q) | Q(proveedor__razon_social__icontains=q))
    return render(request, 'compras/list.html', {'compras': qs, 'q': q})


@login_required
@role_required(ADMIN, FLUJO)
def compra_form(request, pk=None):
    obj = get_object_or_404(Compra, pk=pk) if pk else None
    form = CompraForm(request.POST or None, instance=obj)
    if form.is_valid():
        compra = form.save(commit=False)
        compra.usuario = request.user
        compra.save()
        messages.success(request, 'Compra guardada correctamente.')
        return redirect('compra_list')
    return render(request, 'compras/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN, FLUJO)
def compra_delete(request, pk):
    obj = get_object_or_404(Compra, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Compra eliminada.')
    return redirect('compra_list')


# ── FLUJO DE CAJA ──────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN, FLUJO)
def flujo_caja_list(request):
    qs = FlujoCaja.objects.all().order_by('-fecha')
    return render(request, 'flujo_caja/list.html', {'movimientos': qs})


@login_required
@role_required(ADMIN, FLUJO)
def flujo_caja_form(request, pk=None):
    obj = get_object_or_404(FlujoCaja, pk=pk) if pk else None
    form = FlujoCajaForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Movimiento guardado correctamente.')
        return redirect('flujo_caja_list')
    return render(request, 'flujo_caja/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN, FLUJO)
def flujo_caja_delete(request, pk):
    get_object_or_404(FlujoCaja, pk=pk).delete()
    messages.success(request, 'Movimiento eliminado.')
    return redirect('flujo_caja_list')


# ── USUARIOS ───────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN)
def usuario_list(request):
    q = request.GET.get('q', '')
    qs = Usuario.objects.filter(activo=True).select_related('rol')
    if q:
        qs = qs.filter(Q(nombre__icontains=q) | Q(correo__icontains=q))
    return render(request, 'usuarios/list.html', {'usuarios': qs, 'q': q})


@login_required
@role_required(ADMIN)
def usuario_form(request, pk=None):
    obj = get_object_or_404(Usuario, pk=pk) if pk else None
    form = UsuarioForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Usuario guardado correctamente.')
        return redirect('usuario_list')
    return render(request, 'usuarios/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN)
def usuario_delete(request, pk):
    obj = get_object_or_404(Usuario, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Usuario eliminado.')
    return redirect('usuario_list')


# ── ROLES ──────────────────────────────────────────────────────────────────────

@login_required
@role_required(ADMIN)
def rol_list(request):
    return render(request, 'roles/list.html', {'roles': Rol.objects.filter(activo=True)})


@login_required
@role_required(ADMIN)
def rol_form(request, pk=None):
    obj = get_object_or_404(Rol, pk=pk) if pk else None
    form = RolForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        messages.success(request, 'Rol guardado correctamente.')
        return redirect('rol_list')
    return render(request, 'roles/form.html', {'form': form, 'obj': obj})


@login_required
@role_required(ADMIN)
def rol_delete(request, pk):
    obj = get_object_or_404(Rol, pk=pk)
    obj.activo = False
    obj.save()
    messages.success(request, 'Rol eliminado.')
    return redirect('rol_list')


# ── MENSAJES ───────────────────────────────────────────────────────────────────

@login_required
def mensajes_index(request):
    recibidos = Mensaje.objects.filter(destinatario=request.user).order_by('-fecha_envio')
    enviados = Mensaje.objects.filter(remitente=request.user).order_by('-fecha_envio')
    form = MensajeForm(request.POST or None)
    if form.is_valid():
        msg = form.save(commit=False)
        msg.remitente = request.user
        msg.save()
        messages.success(request, 'Mensaje enviado.')
        return redirect('mensajes')
    return render(request, 'mensajes/index.html', {
        'recibidos': recibidos, 'enviados': enviados, 'form': form
    })


@login_required
def mensaje_leer(request, pk):
    msg = get_object_or_404(Mensaje, pk=pk, destinatario=request.user)
    msg.leido = True
    msg.save()
    return render(request, 'mensajes/index.html', {'mensaje_activo': msg})


# ── PERFIL ─────────────────────────────────────────────────────────────────────

@login_required
def perfil(request):
    form = UsuarioForm(request.POST or None, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, 'Perfil actualizado.')
        return redirect('perfil')
    return render(request, 'perfil/form.html', {'form': form})
