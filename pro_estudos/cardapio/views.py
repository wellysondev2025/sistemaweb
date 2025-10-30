from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Produto
from .serializers import ProdutoSerializer
from django.shortcuts import get_object_or_404
from .models import Categoria
from .serializers import CategoriaSerializer

class ProdutoList(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    # Define permissões para toda a VIEW:
    # GET > público
    # POST > precisa estar logado


    # Método GET > retorna a lista de produtos
    def get(self, request):
        produtos = Produto.objects.all() # Contém todos os objetos Produto no banco
        serializer = ProdutoSerializer(produtos, many=True, context={'request': request}) # 'many=True' porque temos vários objetos Produto e queremos converter todos em JSON
        return Response(serializer.data) # Retorna os produtos em formato JSON
    
    # Método POST > Cria um novo produto
    def post(self, request):
        # Apenas usuários logados podem criar (ISAuthenticatedOrReadOnly já faz a checagem)
        serializer = ProdutoSerializer(data=request.data, context={'request': request})
        # Aqui pegamos os dados enviados pelo cliente e inicializamos o serializer

        if serializer.is_valid(): #Verifica se os dados são válidps(tipo, obrigatoriedade, etc..)
            serializer.save() # Salva o novo produto no banco de dados
            return Response(serializer.data, status=status.HTTP_201_CREATED) # Retorna o produto criado com status HTTP 201 (Created)
        
        # Se os dados forem inválidos, retorna os erros com status 400 ( Bad Request )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProdutoDetail(APIView):

    permission_classes = [permissions.IsAdminUser]
    # Só permite usuários administradores (is_staff=True) mexer nos produts


    # Função auxiliar parar pegar o produto ou retornar 404
    def get_object(self, pk):
        return get_object_or_404(Produto, pk=pk) # retorna o produto ou envia 404

    # GET > Detalhes de um produto específico
    def get(self, request, pk):
        produto = self.get_object(pk)
        serializer = ProdutoSerializer(produto, context={'request': request})
        return Response(serializer.data)
    
    # PUT > Atualiza todos os campos do produto
    def put(self, resquest, pk):
        produto = self.get_object(pk)
        serializer = ProdutoSerializer(produto, data=resquest.data)
        # data=request.data indica que estamos sobrescreevendo todos os campos

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data) # Retorna o produto atualizado
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PATCH > Atualiza apenas alguns campos
    def patch(self, request, pk):
        produto = self.get_object(pk)
        serializer = ProdutoSerializer(produto, data=request.data, partial=True)
        # partial=True permite atualizar apenas os campos enviados

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        produto = self.get_object(pk)
        produto.delete()  # Remove do banco
        return Response(status=status.HTTP_204_NO_CONTENT)  # Retorna "No Content"

class ProdutosDeleteAll(APIView):

    permission_classes = [permissions.IsAdminUser]

    def delete(self, request):
        count, _ = Produto.objects.all().delete()
        return Response(
            {"mensagem": f"{count} produtos foram deletados"},
             status=status.HTTP_204_NO_CONTENT
        )


### ---------------- VIEWS CATEGORIA ----------------- ###


# Lista e cria categorias
class CategoriaList(APIView):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]  
    # GET público, POST precisa estar logado

    def get(self, request):
        categorias = Categoria.objects.all()  # Pega todas as categorias
        serializer = CategoriaSerializer(categorias, many=True)  # Converte para JSON
        return Response(serializer.data)  # Retorna JSON

    def post(self, request):
        serializer = CategoriaSerializer(data=request.data)  # Recebe dados do frontend
        if serializer.is_valid():
            serializer.save()  # Salva nova categoria no banco
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Detalhes, atualização e exclusão de uma categoria
class CategoriaDetail(APIView):
    permission_classes = [permissions.IsAdminUser]  # Só admin pode alterar/deletar

    def get_object(self, pk):
        return get_object_or_404(Categoria, pk=pk)  # Retorna categoria ou 404

    def get(self, request, pk):
        categoria = self.get_object(pk)
        serializer = CategoriaSerializer(categoria)
        return Response(serializer.data)

    def put(self, request, pk):
        categoria = self.get_object(pk)
        serializer = CategoriaSerializer(categoria, data=request.data)  # Atualiza todos os campos
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        categoria = self.get_object(pk)
        serializer = CategoriaSerializer(categoria, data=request.data, partial=True)  # Atualiza parcialmente
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        categoria = self.get_object(pk)
        categoria.delete()  # Remove do banco
        return Response(status=status.HTTP_204_NO_CONTENT)
