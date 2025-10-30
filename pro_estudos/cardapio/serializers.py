from rest_framework import serializers
from .models import Produto, Categoria

class ProdutoSerializer(serializers.ModelSerializer):
    imagem_url = serializers.SerializerMethodField()  # apenas para GET
    imagem = serializers.ImageField(required=False)  # permite upload no POST/PUT
    class Meta:
        model = Produto
        fields = ['id', 'nome', 'preco', 'categoria', 'imagem', 'imagem_url']

    def get_imagem_url(self, obj):
        request = self.context.get('request')
        if obj.imagem and request:
            # Retorna URL completa, ex: http://127.0.0.1:8000/media/produtos/calabresa.jpg
            return request.build_absolute_uri(obj.imagem.url)
        return None


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nome', 'descricao']  # Campos que vão para a API