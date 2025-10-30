from django.db import models

# Create your models here.
class Produto(models.Model):
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=6, decimal_places=2)
    categoria = models.ForeignKey(
        'Categoria',               # modelo relacionado
        on_delete=models.SET_NULL, # se a categoria for deletada, o campo fica NULL
        null=True,                 # permite valor nulo
        blank=True,                # permite vazio no admin
        related_name='produtos'    # permite acessar produtos de uma categoria: categoria.produtos.all()
    )

    imagem = models.ImageField(
        upload_to='produtos/',  # pasta dentro de MEDIA_ROOT onde a imagem será salva
        null=True,
        blank=True
    )


    def __str__(self):
        return self.nome


class Categoria(models.Model):
    nome = models.CharField(max_length=50)  # Nome da categoria, obrigatório
    descricao = models.TextField(blank=True, null=True)  # Descrição opcional

    def __str__(self):
        return self.nome  # Representação da categoria no admin ou no Django shell