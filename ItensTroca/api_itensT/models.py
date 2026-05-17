from django.db import models

class ItensTroca(models.Model): 
    
    id = models.AutoField(primary_key=True)
    recompensa = models.TextField(())
    troca = models.TextField(())
    quantidade = models.IntegerField()
    
    def __str__(self):
        return self.id