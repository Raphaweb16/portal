from django.db import models

# Create your models here.

class Curso(models.Model):
    # texto curto
    titulo= models.CharField(max_length=100)
    # texto longo
    descricao= models.TextField()
    # inteiro positivo
    carga_horaria= models.PositiveIntegerField() 
    vagas= models.PositiveIntegerField() 
    # texto com opçoes
    # definindo as opçoes de valores do campo
    STATUS_CHOICES = [("planejado","Planejado"),
                    ("inscricoes","Incrições abertas"),
                    ("ativo","Ativo"),
                    ("encerrado","Encerrado") 
                    ]
    status = models.CharField(max_length = 20,
                              choices = STATUS_CHOICES,
                              default = "planejado"
                             )
    
    # valor de data
    data_inicio = models.DateField()

    nivel = models.CharField(max_length = 20,
                             default = "iniciante"
                            )
    
    def __str__(self) -> str:
            return super().__str__()

    # def __str__(self):
    #     # ela reescreve o objeto para
    #     # a forma de texto/string
    #     return self.titulo()   
    # valores booleanos verdadeiro ou falso 