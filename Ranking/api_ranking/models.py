from django.db import models

class Ranking(models.Model): 
    
    id = models.AutoField(primary_key=True)
    usuario_id = models.IntegerField()
    pontos_totais = models.IntegerField()
    posicao = models.IntegerField()
    nivel = models.IntegerField()
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.id