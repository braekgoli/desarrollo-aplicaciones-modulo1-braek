![Infografía Metodología en V](./infografia.png)

# Desarrollo de Aplicaciones I - Módulo I

## A. Metodología de Desarrollo en V (Rama Descendente)

El desarrollo de esta aplicación web se rige bajo la **Metodología en V**, estructurando la fase descendente de verificación desde la concepción de requisitos hasta el punto de inflexión (codificación).

```mermaid
graph TD
    A[1. Análisis de Requisitos<br/>Definición de necesidades y 4 roles de usuario] --> B[2. Análisis del Sistema<br/>Arquitectura MVT en Django y flujo de sesiones]
    B --> C[3. Diseño de Software / Arquitectura<br/>Stack: Python, Django, Vite.js y Docker]
    C --> D[4. Diseño de Módulos<br/>App 'accounts' para perfiles/roles y App 'core' para vistas]
    D --> E((5. Punto de Inflexión:<br/>CODIFICACIÓN))
    style E fill:#ff9900,stroke:#333,stroke-width:2px,color:#000
```

### A.1 Contenido de la Fase de Verificación (Rama Descendente)

1. **Análisis de Requisitos (Requirement Gathering):**
   * El sistema requiere un control de acceso con formulario de registro completo (usuario, nombre, apellido, correo y contraseña) e inicio de sesión.
   * Clasificación automática de privilegios en 4 niveles o roles: **Administrador**, **Gestor**, **Usuario** (asignado automáticamente al registrarse) y **Visitante** (usuarios no autenticados).
   * Panel administrativo capaz de listar perfiles y filtrar usuarios según su grupo/rol.

2. **Análisis del Sistema (System Analysis):**
   * Comportamiento basado en la arquitectura Modelo-Vista-Plantilla (MVT) de Django.
   * Uso de señales (`signals`) internas del sistema para interceptar la creación de un usuario, crear su perfil extendido y asignarle el grupo `Usuario` sin intervención manual.

3. **Diseño de Software / Arquitectura (Software Design):**
   * **Entorno contenerizado:** Docker y Docker Compose para garantizar que el sistema funcione igual en cualquier equipo.
   * **Backend:** Python 3.11 y Framework Django 4.2, apoyado en las librerías `Pillow` (procesamiento de imágenes de perfil) y `django-crispy-forms` con `Bootstrap 5`.
   * **Frontend Bundler:** Servicio contenedorizado con Node.js preparado para **Vite.js**.
   * **Control de Versiones:** Git y GitHub.

4. **Diseño de Módulos (Module Design):**
   * **Módulo `accounts`:** Contiene el modelo `Profile` (relación 1 a 1 con `User`), el archivo `signals.py` para la creación automática de los grupos (`Administrador`, `Gestor`, `Usuario`) y la configuración avanzada en `admin.py`.
   * **Módulo `core`:** Gestiona el formulario extendido `CustomUserCreationForm`, las rutas de autenticación (`login`, `logout`, `register`) y las plantillas dinámicas por rol.

5. **Punto de Inflexión - Codificación (Coding):**
   * Implementación secuencial y documentada del código fuente detallada en los archivos de este repositorio.
   # Desarrollo de Aplicaciones I - Módulo I


   ---

## 🚀 Módulo II: Arquitectura API REST (DRF) y Frontend Desacoplado (Vite.js)

![Infografía Módulo II - Apps y API REST](./infografia_modulo2.png)

### 1. Aplicación `catalogo` convertida en API REST (Django REST Framework)
* **Modelo (`catalogo/models.py`):** Entidad `Videojuego` persistida en SQLite con título, plataforma, categoría, URL de portada, sinopsis, disponibilidad y fecha de creación.
* **Serialización y Validación (`catalogo/serializers.py`):** `VideojuegoSerializer` convierte los objetos del ORM a formato JSON y valida la integridad de los campos.
* **Operaciones CRUD (`catalogo/views.py` y `catalogo/urls.py`):** Implementación de `ModelViewSet` y `DefaultRouter`, exponiendo automáticamente los endpoints `GET`, `POST`, `PUT`, `PATCH` y `DELETE` en `/api/v1/videojuegos/`.

### 2. Seguridad y Documentación de la API
* **Seguridad CORS (`django-cors-headers`):** Restricción de orígenes cruzados permitiendo únicamente peticiones desde el servidor Frontend autorizado (`http://localhost:5173`).
* **Control de tráfico (Throttling):** Límite de peticiones por hora para usuarios anónimos y autenticados configurado en `REST_FRAMEWORK`.
* **Documentación Interactiva (`drf-spectacular`):** Esquema OpenAPI y consola Swagger UI autogenerada en `/api/docs/`.

### 3. Frontend en Vite.js + React (`/client`)
* Consumo asíncrono de la API REST mediante **Axios** (`src/api/videojuegos.api.js`).
* Enrutamiento SPA con **React Router**, validación de formularios con **React Hook Form** y alertas visuales con **React Hot Toast**.

* **Autor:** Braek Golindano | **C.I:** 31.438.110
* **Subproyecto:** Desarrollo de Aplicaciones I | **Sección:** T-01
* **Profesor:** Rafael Alexander, Barrios Rojas
---
