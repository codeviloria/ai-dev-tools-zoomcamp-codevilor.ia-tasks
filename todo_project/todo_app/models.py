from django.db import models

# Create your models here.

class Todo(models.Model):
    # Título de la tarea
    title = models.CharField(max_length=200)
    # Descripción detallada de la tarea
    description = models.TextField()
    # Fecha límite para completar la tarea (opcional)
    due_date = models.DateField(null=True, blank=True)
    # Indica si la tarea ha sido completada
    completed = models.BooleanField(default=False)
    # Fecha y hora de creación de la tarea (se establece automáticamente al crear)
    created_at = models.DateTimeField(auto_now_add=True)
    # Fecha y hora de la última actualización de la tarea (se actualiza automáticamente al guardar)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        # Ordenar las tareas por fecha de creación de forma descendente
        ordering = ['-created_at']
        # Nombre de la tabla en plural para el administrador de Django
        verbose_name_plural = "Todos"

    def __str__(self):
        # Representación en cadena del objeto Todo, mostrando su título
        return self.title
