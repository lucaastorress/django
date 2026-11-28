from django.db import models

#criando uma tabela de banco de dados e informando ao django qual tipo de dados serao armazenados e como deve validar esses dados

class Curso(models.Model):
    #texto curto
    titulo=models.CharField(max_length=100)
    #texto longo
    descricao=models.TextField()
    #inteiro positivo
    carga_horaria=models.PositiveBigIntegerField()
    #vagas
    vagas=models.PositiveBigIntegerField()
    #texto com opcoes
    #definindo as opçoes com valores de campo
    STATUS_CHOICES = [("planejado","Planejado"),
                      ("inscricoes","Incrições abertas"),
                      ("ativo","Ativo"),
                      ("encerrado","Encerrado"),
                      
                      
                      ]
    

    status =models.CharField(max_length = 20, choices = STATUS_CHOICES, default= "planejado" )

    #valor de data
    data_inicio = models.DateField()
    nivel = models.CharField(max_length = 20, default= "iniciante")


    #reescreve para forma de texto
    def __str__(self):
        return self.titulo