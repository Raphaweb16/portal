
from django import forms  
from django.forms import ModelForm
from .models import Curso
from django.contrib.auth.forms import AuthenticationForm

# AuthenticationForm reponsável por autenticar usuario
class LoginForm(AuthenticationForm):
    username = forms.CharField(
         label= "Usuário",
         widget= forms.TextInput(
            attrs={
             "class":"form-control",
             "placeholder": "Digite seu usuário"
            } 
        )
    )

    password= forms.CharField(
        label="Senha",
        strip=False,
        widget= forms.PasswordInput(
            attrs={
            "class":"form-control",
                "placeholder": "Digite sua senha"
            }     

        )
    ) 

class CursoForm(ModelForm):
    class Meta: 
        model= Curso
        fields= ['titulo', 'descricao',
                'carga_horaria',
                'vagas',
                'status',
                'data_inicio',
                'nivel']
        labels = {
            'titulo' : 'Titulo',
            'descricao' : 'Descrição',
            'carga-horaria' : 'Carga Horaria',
            'vagas' : 'Vagas',
            'data_inicio' : 'Data Inicio',
            'nivel' : 'Nivel',
            'status' : 'Status',
        }

        widgets = {
            'data_inicio': forms.DateInput(
                attrs={'type': 'date'}
            ),
            "titulo": forms.TextInput(
            attrs={"class": "form-control"}
            ),
            "descricao": forms.Textarea(
            attrs={"class": "form-control", "rows": 4}
            ),
            "carga_horaria": forms.NumberInput(
            attrs={"class": "form-control", "min": 1}
            ),
            "vagas": forms.NumberInput(
            attrs={"class": "form-control", "min": 1}
            ),
            "data_inicio": forms.DateInput(
            attrs={"class": "form-control", "type": "date"}
            ),
            "nivel": forms.TextInput(
            attrs={"class": "form-control"}
            ),
            "status": forms.Select(
            attrs={"class": "form-control"}
            ),             
        }