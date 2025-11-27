from django.test import TestCase, Client
from django.urls import reverse
from .models import Todo
from datetime import date, timedelta

# Prueba para el modelo Todo
class TodoModelTest(TestCase):
    def setUp(self):
        # Configuración inicial para las pruebas del modelo
        self.todo = Todo.objects.create(
            title='Mi primera tarea',
            description='Esta es la descripción de mi primera tarea.',
            due_date=date.today() + timedelta(days=7),
            completed=False
        )

    def test_todo_creation(self):
        # Verifica que la tarea se haya creado correctamente
        self.assertEqual(self.todo.title, 'Mi primera tarea')
        self.assertEqual(self.todo.description, 'Esta es la descripción de mi primera tarea.')
        self.assertEqual(self.todo.due_date, date.today() + timedelta(days=7))
        self.assertFalse(self.todo.completed)
        self.assertIsNotNone(self.todo.created_at)
        self.assertIsNotNone(self.todo.updated_at)
        self.assertEqual(str(self.todo), 'Mi primera tarea') # Verifica el método __str__

    def test_todo_completion(self):
        # Verifica la funcionalidad de marcar la tarea como completada
        self.todo.completed = True
        self.todo.save()
        self.assertTrue(self.todo.completed)

    def test_todo_due_date_optional(self):
        # Verifica que la fecha de vencimiento sea opcional
        todo_no_date = Todo.objects.create(
            title='Tarea sin fecha',
            description='Esta tarea no tiene fecha de vencimiento.'
        )
        self.assertIsNone(todo_no_date.due_date)

# Prueba para las vistas
class TodoViewTest(TestCase):
    def setUp(self):
        # Configuración inicial para las pruebas de vista
        self.client = Client()
        self.todo1 = Todo.objects.create(
            title='Tarea Uno',
            description='Descripción de la tarea uno.',
            due_date=date.today() + timedelta(days=1),
            completed=False
        )
        self.todo2 = Todo.objects.create(
            title='Tarea Dos',
            description='Descripción de la tarea dos.',
            due_date=date.today() + timedelta(days=2),
            completed=True
        )

    def test_todo_list_view(self):
        # Prueba que la vista de la lista de tareas funciona correctamente
        response = self.client.get(reverse('todo_app:todo_list'))
        self.assertEqual(response.status_code, 200) # Verifica que la respuesta sea exitosa (código 200)
        self.assertTemplateUsed(response, 'todo_app/todo_list.html') # Verifica que se use la plantilla correcta
        self.assertContains(response, self.todo1.title) # Verifica que el título de la tarea esté en el contenido
        self.assertContains(response, self.todo2.title)

    def test_todo_detail_view(self):
        # Prueba que la vista de detalles de la tarea funciona correctamente
        response = self.client.get(reverse('todo_app:todo_detail', args=[self.todo1.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todo_app/todo_detail.html')
        self.assertContains(response, self.todo1.title)
        self.assertContains(response, self.todo1.description)

        # Prueba con una tarea que no existe
        response = self.client.get(reverse('todo_app:todo_detail', args=[999]))
        self.assertEqual(response.status_code, 404) # Debería devolver un error 404

    def test_todo_create_view(self):
        # Prueba la creación de una nueva tarea a través de la vista
        response = self.client.get(reverse('todo_app:todo_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todo_app/todo_form.html')

        new_todo_data = {
            'title': 'Nueva Tarea Creada',
            'description': 'Descripción de la nueva tarea.',
            'due_date': (date.today() + timedelta(days=3)).strftime('%Y-%m-%d'),
            'completed': False
        }
        response = self.client.post(reverse('todo_app:todo_create'), new_todo_data)
        self.assertEqual(response.status_code, 302) # Verifica redirección después de crear (código 302)
        self.assertTrue(Todo.objects.filter(title='Nueva Tarea Creada').exists()) # Verifica que la tarea se haya guardado


    def test_todo_update_view(self):
        # Prueba la actualización de una tarea existente a través de la vista
        response = self.client.get(reverse('todo_app:todo_update', args=[self.todo1.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todo_app/todo_form.html')
        self.assertContains(response, self.todo1.title)

        updated_todo_data = {
            'title': 'Tarea Uno Actualizada',
            'description': 'Descripción actualizada de la tarea uno.',
            'due_date': (date.today() + timedelta(days=10)).strftime('%Y-%m-%d'),
            'completed': True
        }
        response = self.client.post(reverse('todo_app:todo_update', args=[self.todo1.pk]), updated_todo_data)
        self.assertEqual(response.status_code, 302)
        self.todo1.refresh_from_db() # Recarga la tarea desde la base de datos
        self.assertEqual(self.todo1.title, 'Tarea Uno Actualizada')
        self.assertTrue(self.todo1.completed)

    def test_todo_delete_view(self):
        # Prueba la eliminación de una tarea a través de la vista
        response = self.client.post(reverse('todo_app:todo_delete', args=[self.todo1.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Todo.objects.filter(pk=self.todo1.pk).exists()) # Verifica que la tarea ya no exista

    def test_todo_toggle_complete_view(self):
        # Prueba la funcionalidad de cambiar el estado de completado
        initial_completed_status = self.todo1.completed
        response = self.client.post(reverse('todo_app:todo_toggle_complete', args=[self.todo1.pk]))
        self.assertEqual(response.status_code, 302)
        self.todo1.refresh_from_db()
        self.assertEqual(self.todo1.completed, not initial_completed_status) # Verifica que el estado haya cambiado

        # Cambia el estado de la tarea2 (que inicialmente está completada)
        initial_completed_status_2 = self.todo2.completed
        response = self.client.post(reverse('todo_app:todo_toggle_complete', args=[self.todo2.pk]))
        self.assertEqual(response.status_code, 302)
        self.todo2.refresh_from_db()
        self.assertEqual(self.todo2.completed, not initial_completed_status_2)
