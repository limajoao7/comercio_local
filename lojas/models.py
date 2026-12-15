from django.db import models

class Loja(models.Model):

    CATEGORIAS = [
        ('Comidas', 'Comidas'),
        ('Restaurantes', 'Restaurantes'),
        ('Roupas', 'Roupas'),
        ('Calcados', 'Calçados'),
        ('Servicos', 'Serviços'),
        ('Mercados', 'Mercados'),
        ('Outros', 'Outros'),
    ]

    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=200)
    contato = models.CharField(max_length=30, default='')
    categoria = models.CharField(max_length=50, choices=CATEGORIAS)
    horario = models.CharField(max_length=100)

    def __str__(self):
        return self.nome