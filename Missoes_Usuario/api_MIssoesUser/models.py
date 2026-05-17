from django.db import models

class MissoesUsuario(models.Model): 
    
    id = models.AutoField(primary_key=True)
    usuario_id = models.IntegerField()
    missao_id = models.IntegerField()
    status = models.CharField(max_length=20)
    data_conclusao = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.id