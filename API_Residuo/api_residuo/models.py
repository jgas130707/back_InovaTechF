from django.db import models

class Residuo(models.Model): 
    
    tipo = models.CharField(max_length=100)
    classificacao  = models.TextField()
    quantidade  = models.IntegerField()
    estado  = models.CharField(max_length=100)

    def __str__(self):
        return self.tipo
