from django.urls import path
from .views import PedidoList, PedidoDetail

urlpatterns = [
    path('pedidos/', PedidoList.as_view()),           # GET lista / POST cria
    path('pedidos/<int:pk>/', PedidoDetail.as_view()) # GET, PATCH, DELETE de um pedido
]
