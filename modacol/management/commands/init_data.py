from django.core.management.base import BaseCommand
from modacol.models import Rol, Usuario


class Command(BaseCommand):
    help = 'Crea roles y usuarios iniciales (equivalente a DataInitializer de Spring)'

    def handle(self, *args, **kwargs):
        roles_data = ['ADMIN', 'FLUJO_DE_CAJA', 'OPERATIVO']
        roles = {}
        for tipo in roles_data:
            rol, _ = Rol.objects.get_or_create(tipo=tipo)
            roles[tipo] = rol

        usuarios_iniciales = [
            {'correo': 'admin@modacol.com', 'nombre': 'Administrador', 'password': 'admin123', 'rol': 'ADMIN'},
            {'correo': 'flujo@modacol.com', 'nombre': 'Flujo de Caja', 'password': 'flujo123', 'rol': 'FLUJO_DE_CAJA'},
            {'correo': 'operativo@modacol.com', 'nombre': 'Operativo', 'password': 'operativo123', 'rol': 'OPERATIVO'},
        ]

        for data in usuarios_iniciales:
            if not Usuario.objects.filter(correo=data['correo']).exists():
                u = Usuario(nombre=data['nombre'], correo=data['correo'], rol=roles[data['rol']])
                u.set_password(data['password'])
                u.save()
                self.stdout.write(f"Usuario creado: {data['correo']}")
            else:
                self.stdout.write(f"Ya existe: {data['correo']}")

        self.stdout.write(self.style.SUCCESS('Inicialización completada.'))
