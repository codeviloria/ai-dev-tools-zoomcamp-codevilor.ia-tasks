"""
Configuración de URLs para el proyecto todo_project.

La lista `urlpatterns` enruta las URLs a las vistas. Para más información, consulta:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Ejemplos:
Vistas de función
    1. Añade una importación:  from my_app import views
    2. Añade una URL a urlpatterns:  path('', views.home, name='home')
Vistas basadas en clases
    1. Añade una importación:  from other_app.views import Home
    2. Añade una URL a urlpatterns:  path('', Home.as_view(), name='home')
Incluir otro URLconf
    1. Importa la función include(): from django.urls import include, path
    2. Añade una URL a urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include # Importar include

urlpatterns = [
    # URL para el panel de administración de Django
    path('admin/', admin.site.urls),
    # Incluye las URLs de la aplicación `todo_app` en la raíz del sitio
    path('', include('todo_app.urls')),
]
