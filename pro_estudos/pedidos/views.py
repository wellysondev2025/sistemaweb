from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import Pedido
from .serializers import PedidoSerializer
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404


# Lista pedidos e cria novos pedidos
class PedidoList(APIView):
    permission_classes = [IsAuthenticated] # Agora apenas usuários autenticados podem usar POST

    def get(self, request):
        if request.user.is_staff:
            # Admin vê todos os pedidos
            pedidos = Pedido.objects.all()
        else:
            # Cliente só vê os próprios pedidos
            pedidos = Pedido.objects.filter(cliente=request.user)
        serializer = PedidoSerializer(pedidos, many=True)
        return Response(serializer.data)

    def post(self, request):
        # Passa o request no context para que o serializer consiga usar self.context['request'].user
        serializer = PedidoSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Detalhes, atualizar status ou deletar um pedido
class PedidoDetail(APIView):
    permission_classes = [permissions.IsAdminUser]  # só admins podem atualizar ou deletar

    def get_object(self, pk):
        pedido = get_object_or_404(Pedido, pk=pk)
        if not self.request.user.is_staff and pedido.cliente != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Você não pode acessar este pedido.")
        return pedido

    def get(self, request, pk):
        pedido = self.get_object(pk)
        serializer = PedidoSerializer(pedido)
        return Response(serializer.data)

    def patch(self, request, pk):
        pedido = self.get_object(pk)
        serializer = PedidoSerializer(pedido, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        pedido = self.get_object(pk)
        pedido.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
