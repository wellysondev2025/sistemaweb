from rest_framework import serializers
from .models import Pedido, ItemPedido
from cardapio.serializers import ProdutoSerializer
from cardapio.models import Produto  # ← ESSA LINHA ERA NECESSÁRIA

# Serializer para leitura dos itens do pedido (GET)
class ItemPedidoReadSerializer(serializers.ModelSerializer):
    produto = ProdutoSerializer(read_only=True)  # retorna todos os dados do produto

    class Meta:
        model = ItemPedido
        fields = ['id', 'produto', 'quantidade', 'preco_unitario']

# Serializer para escrita dos itens do pedido (POST)
class ItemPedidoWriteSerializer(serializers.ModelSerializer):
    produto = serializers.PrimaryKeyRelatedField(queryset=Produto.objects.all())  # envia só o ID do produto

    class Meta:
        model = ItemPedido
        fields = ['produto', 'quantidade', 'preco_unitario']

# Serializer do pedido completo
class PedidoSerializer(serializers.ModelSerializer):
    # GET usa serializer de leitura, POST usa serializer de escrita
    itens = ItemPedidoReadSerializer(many=True, read_only=True)
    itens_ids = ItemPedidoWriteSerializer(many=True, write_only=True)  # só para criação

    class Meta:
        model = Pedido
        fields = ['id', 'criado_em', 'status', 'itens', 'itens_ids']

    def create(self, validated_data):
        itens_data = validated_data.pop('itens_ids')  # pega os itens enviados no POST
        pedido = Pedido.objects.create(cliente=self.context['request'].user, **validated_data)
        for item in itens_data:
            ItemPedido.objects.create(
                pedido=pedido,
                produto=item['produto'],
                quantidade=item['quantidade'],
                preco_unitario=item['preco_unitario']
            )
        return pedido
