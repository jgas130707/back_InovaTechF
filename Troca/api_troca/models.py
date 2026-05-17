from django.db import models

class Troca(models.Model): 
    
    id = models.AutoField(primary_key=True)
    usuario_id = models.IntegerField()
    data_troca = models.DateTimeField(auto_now_add=True)
    pontos_utilizados = models.IntegerField()
    status = models.CharField(max_length=50)
    codigo_retirada = models.CharField(max_length=100)

    def __str__(self):
        return self.id