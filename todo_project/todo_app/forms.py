from django import forms
from .models import Todo

# Formulario para crear y actualizar tareas
class TodoForm(forms.ModelForm):
    class Meta:
        # Modelo asociado a este formulario
        model = Todo
        # Campos del modelo que se incluirán en el formulario
        fields = ['title', 'description', 'due_date', 'completed']
        # Widgets personalizados para los campos del formulario
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}), # Usa un input de tipo fecha para due_date
        }
