from django.contrib.auth.forms import AuthenticationForm
from django import forms
from .models import Curso
from django.forms import ModelForm

class LoginForm(AuthenticationForm):
    username= forms.CharField(
        label="Usuário",
        widget=forms.TextInput(attrs={"class":"form-control", "placeholder":"Digite seu usuário"})
        


    )
    password=forms.CharField(
        label="Senha",
        strip=False,
        widget=forms.PasswordInput(attrs={"class":"form-control", "placeholder":"Digite sua senha"})
    )


class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso 
        fields = [
            "titulo", "descricao", "carga_horaria", "vagas", "data_inicio", "nivel", "status"
        ]

        labels = {'titulo' : 'Titulo',
                  'descricao': 'Descrição',
                  'carga_horaria': 'Carga horária',
                  'vagas': 'Vagas',
                  'data_inicio': 'Data de início',
                  'nivel': 'Nível',
                  'status': 'Status',
                  
                  
                  }

        widgets = {"data_inicio": forms.DateInput(attrs={"type":"date"}),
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

            "nivel": forms.TextInput(
            attrs={"class": "form-control"}
            ),
            "status": forms.Select(
            attrs={"class": "form-control"}
            )              
        }



        