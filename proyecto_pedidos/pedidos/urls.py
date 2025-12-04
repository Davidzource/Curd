from django.urls import path
from . import views

urlpatterns = [
    # Ruta raíz del módulo "pedidos".
    # Cuando el usuario entra a /pedidos/, Django ejecuta la función listar_pedidos()
    path('', views.lista_pedidos, name='lista_pedidos'),
    
    # Ruta para crear un nuevo pedido
    path('crear/', views.crear_pedido, name='crear_pedido'),
    
    # Ruta para ver los detalles de un pedido específico
    path('<int:pk>/', views.ver_pedido, name='ver_pedido'),
    
    # Ruta para actualizar un pedido existente
    # URL: /pedidos/editar/5/
    path('editar/<int:pk>/', views.actualizar_pedido, name='actualizar_pedido'),
    
    # Ruta para eliminar un pedido
    path('eliminar/<int:pk>/', views.eliminar_pedido, name='eliminar_pedido'),
]
