from django.db import models

class Usuario(models.Model): 
    
    id = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    cpf  = models.IntegerField()
    email = models.EmailField()
    telefone = models.CharField(max_length=20)
    endereco = models.CharField(max_length=200)
    bairro = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=100)
    cep = models.CharField(max_length=20)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    nivel = models.CharField(max_length=20)
    pontos  = models.IntegerField()
    historico_denuncia  = models.TextField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return self.id