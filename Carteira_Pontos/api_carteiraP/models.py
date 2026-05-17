from django.db import models

class CarteiraPonto(models.Model): 
    
    id = models.AutoField(primary_key=True)
    usuario_id = models.IntegerField()
    tipo = models.CharField(max_length=100)
    pontos = models.IntegerField()
    descricao = models.TextField()
    data = models.DateField()
    referencia_id = models.IntegerField()
    
    def __str__(self):
        return self.id