from django.db import models
from django.core.exceptions import ValidationError


class Pedido(models.Model):
    ESTADOS_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('procesando', 'Procesando'),
        ('enviado', 'Enviado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]

    cliente = models.CharField(max_length=100)
    fecha_pedido = models.DateTimeField(auto_now_add=True)
    producto = models.CharField(max_length=100)
    cantidad = models.PositiveIntegerField(default=1)
    estado = models.CharField(max_length=20, choices=ESTADOS_CHOICES, default='pendiente')

    class Meta:
        ordering = ['-fecha_pedido']
        verbose_name = 'pedido'
        verbose_name_plural = 'pedidos'

    def __str__(self):
        pk = self.pk if self.pk else 'nuevo'
        return f"Pedido #{pk}: {self.producto} para {self.cliente}"