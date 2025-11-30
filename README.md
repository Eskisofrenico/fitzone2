# FitZone Gym - Sistema de Gestión de Gimnasio

Aplicación web desarrollada con Django para la gestión de un gimnasio, incluyendo clases, instructores, membresías y sistema de usuarios con permisos.

## Características

### 1. Gestión de Usuarios y Permisos
- Sistema de grupos con permisos diferenciados
- **Gestores**: Permisos completos sobre clases (crear, modificar, eliminar, ver)
- **Clientes**: Solo permiso de visualización de clases
- Formularios de registro separados para cada tipo de usuario
- Acceso al panel de administración de Django

### 2. Formulario de Contacto
- Formulario de contacto integrado con Mailtrap
- Envío de emails a sandbox de testing
- Validación de campos con django-crispy-forms

### 3. API REST
- API local con métodos GET y POST
- Endpoint: `/api/classes/`
- Modelo: GymClass (9 atributos)
- Sin requerimiento de autenticación
- Integración que consume la API desde la aplicación web

### 4. Gestión de Clases e Instructores
- CRUD completo de clases
- Perfiles de instructores
- Sistema de filtros y paginación
- Admin personalizado

## Tecnologías Utilizadas

- **Framework**: Django 5.0+
- **Base de datos**: SQLite3
- **Frontend**: Bootstrap 5, Font Awesome
- **Formularios**: django-crispy-forms + crispy-bootstrap5
- **API**: Django REST + requests

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/Eskisofrenico/fitzone2.git
cd fitzone2
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Configurar Mailtrap (opcional):
   - Crear cuenta en [mailtrap.io](https://mailtrap.io)
   - Editar `fitzone_project/settings.py` líneas 121-122
   - Agregar credenciales SMTP

5. Ejecutar migraciones:
```bash
python manage.py migrate
```

6. Crear superusuario:
```bash
python manage.py createsuperuser
```

7. Ejecutar servidor:
```bash
python manage.py runserver
```

## Rutas Principales

| Ruta | Descripción |
|------|-------------|
| `/` | Página de inicio |
| `/classes/` | Lista de clases |
| `/classes/instructors/` | Lista de instructores |
| `/contact/` | Formulario de contacto |
| `/accounts/registro/gestor/` | Registro de gestores |
| `/accounts/registro/cliente/` | Registro de clientes |
| `/api/classes/` | API REST (GET, POST) |
| `/integration/classes/` | Vista que consume la API |
| `/admin/` | Panel de administración |

## Estructura del Proyecto

```
fitzone_project/
├── accounts/          # Gestión de usuarios y grupos
├── api/              # API REST
├── classes/          # Gestión de clases e instructores
├── core/             # Páginas principales y contacto
├── integration/      # Consumo de la API
├── templates/        # Templates HTML
├── static/           # Archivos estáticos
└── manage.py
```

## Uso de la API

### GET - Obtener todas las clases
```bash
curl http://127.0.0.1:8000/api/classes/
```

### POST - Crear una nueva clase
```bash
curl -X POST http://127.0.0.1:8000/api/classes/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Yoga",
    "description": "Clase de yoga para todos los niveles",
    "instructor_id": 1,
    "schedule": "Lunes 8:00 AM",
    "capacity": 20,
    "duration": 60
  }'
```

## Scripts de Prueba

- `test_api_get.py` - Prueba el método GET de la API
- `test_api_post.py` - Prueba el método POST de la API
- `verificar_instructores.py` - Verifica instructores en la BD

## Configuración

- **Idioma**: Español (es-es)
- **Zona horaria**: America/Santiago
- **Debug**: True (cambiar a False en producción)
- **Allowed hosts**: localhost, 127.0.0.1

## Autor

Francisco Saldivia

## Licencia

Este proyecto fue desarrollado con fines educativos.

