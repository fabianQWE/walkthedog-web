# WalkTheDog - Portal Administrativo y Verificación de Paseadores (CRUD)

Este repositorio contiene la adaptación y despliegue local de la plataforma web **WalkTheDog** (desarrollada sobre un sistema CRUD en **Django**), correspondiente a la evaluación Sumativa 2 de la asignatura Taller de Desarrollo Web y Móvil (Universidad Andrés Bello).

El sistema permite la gestión y auditoría documental (Cédulas de Identidad y comprobantes de domicilio) de los paseadores caninos postulantes, así como el control de cupos en las zonas comunales de cobertura.

---

## Requisitos Previos

* **Python** (versión 3.10 o superior recomendada).
* Entorno virtual de Python configurado.

---

## Instrucciones de Instalación y Despliegue Local

Sigue estos pasos en tu terminal (PowerShell o CMD) dentro de la carpeta raíz del proyecto:

### 1. Clonar o abrir el proyecto en tu editor
Abre la carpeta del proyecto en Visual Studio Code.

### 2. Instalar las dependencias necesarias
El proyecto utiliza un entorno actualizado compatible con versiones modernas de Python y Django, requiriendo principalmente las librerías de manipulación de imágenes y formularios:
```powershell
pip install django pillow django-widget-tweaks
```

### 3. Realizar las migraciones de la base de datos
Sincroniza el modelo relacional con SQLite ejecutando:
```powershell
python manage.py makemigrations
python manage.py migrate
```

### 4. Credenciales de Acceso Administrador (Superusuario)
Para acceder al panel de control y al sistema protegido por el decorador `@login_required`, se ha configurado previamente el siguiente usuario administrador:

* **Usuario:** `admin`
* **Contraseña:** `12345`

*(Nota: Si deseas crear un superusuario nuevo desde cero para el panel de administración de Django, puedes ejecutar en tu terminal: `python manage.py createsuperuser`)*

### 5. Iniciar el servidor de desarrollo local
```powershell
python manage.py runserver
```

Una vez iniciado el servidor, abre tu navegador web e ingresa a las siguientes rutas:
* **Portal Web de Paseadores (CRUD):** `http://127.0.0.1:8000/`
* **Panel de Administración nativo de Django:** `http://127.0.0.1:8000/admin/`

---

## Estructura del Proyecto

* `crud/`: Carpeta de configuración global del proyecto Django (`settings.py`, `urls.py`, `wsgi.py`).
* `apps/movies/`: Aplicación principal renombrada lógicamente al dominio de negocio de WalkTheDog:
  * `models.py`: Entidades relacionales (`Categories` para Zonas de Cobertura y `Movies` para Paseadores Verificados con subida de imágenes).
  * `views.py`: Controladores basados en funciones que resuelven las operaciones CRUD y el control de sesiones.
  * `forms.py`: Formularios dinámicos validados mediante `widget_tweaks`.
  * `templates/movies/`: Vistas HTML basadas en el framework CSS Materialize (`index.html`, `detail.html`, `form.html`, `login.html`).
* `media/paseadores_docs/`: Directorio local de almacenamiento para las evidencias de identidad de los paseadores.