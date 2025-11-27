# Proyecto de Aplicación de Tareas (TODO App)

Este documento proporciona una descripción detallada del proyecto de la aplicación de tareas, incluyendo su estructura, funcionalidades y cómo ejecutarlo.

## Resumen del Proyecto

El objetivo de este proyecto es desarrollar una aplicación web de gestión de tareas (TODO) utilizando el framework Django. La aplicación permite a los usuarios crear, visualizar, editar, eliminar y marcar tareas como completadas.

## Estructura del Proyecto

El proyecto se encuentra en la carpeta `Task-1` y tiene la siguiente estructura:

- `todo_project/`: El proyecto principal de Django.
  - `todo_project/`: Contiene la configuración principal del proyecto.
    - `settings.py`: Configuración de Django.
    - `urls.py`: URLs principales del proyecto.
  - `todo_app/`: La aplicación de Django que contiene la lógica de la aplicación de tareas.
    - `models.py`: Define los modelos de la base de datos para las tareas.
    - `views.py`: Contiene la lógica para manejar las solicitudes y respuestas HTTP.
    - `forms.py`: Define los formularios para crear y editar tareas.
    - `urls.py`: Define las URLs específicas de la aplicación de tareas.
    - `templates/`: Contiene las plantillas HTML para la interfaz de usuario.
      - `base.html`: Plantilla base que contiene la estructura común de las páginas.
      - `todo_list.html`: Muestra la lista de todas las tareas.
      - `todo_detail.html`: Muestra los detalles de una tarea específica.
      - `todo_form.html`: Formulario para crear y editar tareas.
    - `tests.py`: Contiene las pruebas para la aplicación.
- `venv/`: El entorno virtual de Python con las dependencias del proyecto.
- `documentation/`: Esta carpeta, que contiene la documentación del proyecto.

## Funcionalidades

La aplicación de tareas tiene las siguientes funcionalidades:

- **Crear Tareas**: Los usuarios pueden crear nuevas tareas con un título, descripción y una fecha de vencimiento opcional.
- **Ver Tareas**: Todas las tareas se muestran en una lista en la página principal. Los usuarios pueden ver los detalles de cada tarea.
- **Editar Tareas**: Los usuarios pueden editar los detalles de una tarea existente.
- **Eliminar Tareas**: Los usuarios pueden eliminar tareas.
- **Marcar como Completada**: Los usuarios pueden marcar una tarea como completada o pendiente.

## Cómo Ejecutar la Aplicación

Para ejecutar la aplicación, sigue estos pasos:

1. **Activa el entorno virtual**:
   ```bash
   .\Task-1\venv\Scripts\activate
   ```
2. **Navega a la carpeta del proyecto Django**:
    ```bash
    cd Task-1/todo_project
    ```
3. **Inicia el servidor de desarrollo**:
    ```bash
    python manage.py runserver
    ```
4. **Accede a la aplicación**:
   Abre tu navegador y ve a `http://127.0.0.1:8000/`.
