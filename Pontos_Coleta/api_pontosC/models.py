from django.db import models

class PontosColeta(models.Model): 
    
    id = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=200)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=100)
    latitude = models.FloatField()
    longitude = models.FloatField()
    parceiro_id = models.IntegerField()
    horario_funcionamento = models.CharField(max_length=100)
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.id