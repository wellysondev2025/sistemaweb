from django.urls import path
from .views import ProdutoList, ProdutoDetail, ProdutosDeleteAll, CategoriaList, CategoriaDetail

urlpatterns = [
    path('produtos/', ProdutoList.as_view()),           # GET e POST
    path('produtos/<int:pk>/', ProdutoDetail.as_view()), # GET, PUT, PATCH, DELETE
    path('produtos/delete_all/', ProdutosDeleteAll.as_view()), # Deleta todos produtos
    path('categorias/', CategoriaList.as_view()),          # GET e POST
    path('categorias/<int:pk>/', CategoriaDetail.as_view()),  # GET, PUT, PATCH, DELETE    
]   
