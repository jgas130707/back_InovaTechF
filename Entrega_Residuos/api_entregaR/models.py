from django.db import models

class EntregaResiduo(models.Model): 
    
    id = models.AutoField(primary_key=True)
    usuario_id = models.IntegerField()
    data_entrega = models.DateField()
    local_entrega = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    peso_total = models.FloatField()
    pontos_gerados = models.IntegerField()
    
    def __str__(self):
        return self.id