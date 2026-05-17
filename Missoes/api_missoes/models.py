from django.db import models

class Missoes(models.Model): 
    
    id = models.AutoField(primary_key=True)
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    pontos_recompensa = models.IntegerField()
    data_inicio = models.DateField()
    data_fim = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.id