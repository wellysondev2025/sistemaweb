from django.db import models
from cardapio.models import Produto
from django.contrib.auth.models import User


# Create your models here.

class Pedido(models.Model):
    cliente = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='pedidos'
    )

    criado_em = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length = 20,
        choices=[('pendente', 'Pendente'), ('concluido', 'Concluido')],
        default='pendente'
    )

    def __str__(self):
        return f'Pedido {self.id} - {self.cliente_nome}'
    

class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.SET_NULL, null=True)
    quantidade = models.PositiveIntegerField(default=1)
    preco_unitario = models.DecimalField(max_digits = 6, decimal_places=2)

    def __str__(self):
        return f'{self.quantidade} x {self.produto.nome}'