from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from .forms import TodoForm
from django.views.decorators.http import require_POST

# Vista para listar todas las tareas
def todo_list(request):
    todos = Todo.objects.all() # Obtener todas las tareas de la base de datos
    return render(request, 'todo_app/todo_list.html', {'todos': todos}) # Renderizar la plantilla con la lista de tareas

# Vista para ver los detalles de una tarea específica
def todo_detail(request, pk):
    todo = get_object_or_404(Todo, pk=pk) # Obtener la tarea por su clave primaria (pk) o mostrar 404
    return render(request, 'todo_app/todo_detail.html', {'todo': todo}) # Renderizar la plantilla con los detalles de la tarea

# Vista para crear una nueva tarea
def todo_create(request):
    if request.method == 'POST': # Si se envió el formulario
        form = TodoForm(request.POST) # Crear un formulario con los datos enviados
        if form.is_valid(): # Si el formulario es válido
            form.save() # Guardar la nueva tarea en la base de datos
            return redirect('todo_app:todo_list') # Redirigir a la lista de tareas
    else: # Si es una solicitud GET
        form = TodoForm() # Crear un formulario vacío
    return render(request, 'todo_app/todo_form.html', {'form': form, 'title': 'Crear Tarea'}) # Renderizar la plantilla del formulario

# Vista para actualizar una tarea existente
def todo_update(request, pk):
    todo = get_object_or_404(Todo, pk=pk) # Obtener la tarea por su clave primaria o mostrar 404
    if request.method == 'POST': # Si se envió el formulario
        form = TodoForm(request.POST, instance=todo) # Crear un formulario con los datos enviados y la instancia de la tarea
        if form.is_valid(): # Si el formulario es válido
            form.save() # Guardar los cambios en la tarea
            return redirect('todo_app:todo_list') # Redirigir a la lista de tareas
    else: # Si es una solicitud GET
        form = TodoForm(instance=todo) # Crear un formulario prellenado con los datos de la tarea
    return render(request, 'todo_app/todo_form.html', {'form': form, 'title': 'Editar Tarea'}) # Renderizar la plantilla del formulario

# Vista para eliminar una tarea
@require_POST # Asegura que esta vista solo acepte solicitudes POST
def todo_delete(request, pk):
    todo = get_object_or_404(Todo, pk=pk) # Obtener la tarea por su clave primaria o mostrar 404
    todo.delete() # Eliminar la tarea
    return redirect('todo_app:todo_list') # Redirigir a la lista de tareas

# Vista para cambiar el estado de completado de una tarea
@require_POST # Asegura que esta vista solo acepte solicitudes POST
def todo_toggle_complete(request, pk):
    todo = get_object_or_404(Todo, pk=pk) # Obtener la tarea por su clave primaria o mostrar 404
    todo.completed = not todo.completed # Cambiar el estado de completado
    todo.save() # Guardar la tarea con el nuevo estado
    return redirect('todo_app:todo_list') # Redirigir a la lista de tareas
