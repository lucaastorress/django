from typing import Any
from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand



class Command(BaseCommand):
    help = "Cria um grupo de diretor e vincula as permissões de curso"
    def handle(self, *args: Any, **options:Any):
        grupo,criado = Group.objects.get_or_create(name="Diretor")
        permissoes = Permission.objects.filter(content_type__app_label="alunos", codename__in= ["view_curso", "add_curso", "change_curso", "delete_curso"] )
        
        grupo.permissions.set(permissoes)

        acao = "Criado"
        if not criado:
            acao = "atualizado"
        self.stdout.write(self.style.SUCCESS(f'Grupo diretor {acao} com {permissoes.count} permissoes'))        