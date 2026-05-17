from django.db import models

class ItensEntrega(models.Model):
    id = models.AutoField(primary_key=True)
    entrega_id = models.IntegerField()
    residuo_id = models.IntegerField()
    quantidade = models.IntegerField()
    peso = models.FloatField()
    pontos_calculados = models.IntegerField()

    def __str__(self):
        return str(self.id)