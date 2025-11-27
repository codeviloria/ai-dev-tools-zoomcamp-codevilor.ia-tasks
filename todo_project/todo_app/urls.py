from django.urls import path
from . import views

# Define el nombre de la aplicación para usar en las plantillas y redirecciones
app_name = 'todo_app'

# Definición de los patrones de URL para la aplicación 'todo_app'
urlpatterns = [
    # URL para la lista de todas las tareas
    path('', views.todo_list, name='todo_list'),
    # URL para ver los detalles de una tarea específica, identificada por su clave primaria (pk)
    path('<int:pk>/', views.todo_detail, name='todo_detail'),
    # URL para crear una nueva tarea
    path('create/', views.todo_create, name='todo_create'),
    # URL para actualizar una tarea existente, identificada por su clave primaria (pk)
    path('<int:pk>/update/', views.todo_update, name='todo_update'),
    # URL para eliminar una tarea, identificada por su clave primaria (pk)
    path('<int:pk>/delete/', views.todo_delete, name='todo_delete'),
    # URL para cambiar el estado de completado de una tarea, identificada por su clave primaria (pk)
    path('<int:pk>/toggle_complete/', views.todo_toggle_complete, name='todo_toggle_complete'),
]