# Modacol Django

Migración del proyecto Spring Boot + Thymeleaf a Django + Python.

## Requisitos
- Python 3.10+
- PostgreSQL (misma base de datos del proyecto original)

## Instalación y ejecución

```bash
# 1. Crear entorno virtual
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Aplicar migraciones (crea las tablas en PostgreSQL)
python manage.py migrate

# 4. Crear usuarios y roles iniciales
python manage.py init_data

# 5. Correr el servidor
python manage.py runserver
```

Abrir en el navegador: http://localhost:8000

## Usuarios de prueba

| Correo                   | Contraseña     | Rol          |
|--------------------------|----------------|--------------|
| admin@modacol.com        | admin123       | ADMIN        |
| flujo@modacol.com        | flujo123       | FLUJO_DE_CAJA|
| operativo@modacol.com    | operativo123   | OPERATIVO    |

## Configuración de base de datos

Editar `modacol_django/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'Modacol',
        'USER': 'postgres',
        'PASSWORD': '123456789',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Estructura del proyecto

```
modacol_django/
├── manage.py
├── requirements.txt
├── modacol_django/        # Configuración principal
│   ├── settings.py
│   └── urls.py
└── modacol/               # App principal
    ├── models.py          # Entidades (equivalente a entity/)
    ├── views.py           # Controladores (equivalente a controller/)
    ├── forms.py           # Formularios (equivalente a DTO + validaciones)
    ├── urls.py            # Rutas (equivalente a @RequestMapping)
    ├── decorators.py      # Seguridad por roles (equivalente a SecurityConfig)
    ├── context_processors.py
    ├── admin.py
    ├── static/css/        # CSS original copiado
    ├── static/images/     # Imágenes originales copiadas
    ├── templates/
    │   ├── layout/base.html
    │   ├── auth/login.html
    │   ├── dashboard/
    │   ├── categorias/
    │   ├── clientes/
    │   ├── compras/
    │   ├── flujo_caja/
    │   ├── mensajes/
    │   ├── perfil/
    │   ├── productos/
    │   ├── proveedores/
    │   ├── roles/
    │   ├── usuarios/
    │   └── ventas/
    └── management/commands/
        └── init_data.py   # Equivalente a DataInitializer.java
```
"# Modacol_python" 
