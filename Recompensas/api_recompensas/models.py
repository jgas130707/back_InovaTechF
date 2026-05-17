from django.db import models

class Recompensas(models.Model): 
    
    id = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=100)
    descricao = models.CharField(max_length=255)
    pontos_necessarios = models.IntegerField()
    estoque = models.IntegerField()
    imagem = models.URLField(max_length=200)
    parceiro_id = models.IntegerField()
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.id