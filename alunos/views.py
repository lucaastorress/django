from urllib import request
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from alunos.form import CursoForm
from alunos.models import Curso
from django.contrib.auth.decorators import(login_required, permission_required)
# Create your views here.




def inicio(request):
    
    lista_cursos = Curso.objects.order_by("titulo")
    contexto = {'cursos' : lista_cursos}
    return render(request, 'alunos/inicio.html' , contexto)


def cursos(request): 

    lista_cursos = Curso.objects.order_by("titulo")
    contexto = {'cursos' : lista_cursos}
    return render(request,'alunos/cursos.html', contexto) 

def sobre(request):
    return render(request, 'alunos/sobre.html') 





@login_required
@permission_required("alunos.view_curso", raise_exception=True)
def painel_cursos(request):
    lista_cursos = Curso.objects.order_by("titulo")
    contexto = {'cursos' : lista_cursos, 'total_cursos': lista_cursos.count()}
    return render(request, 'alunos/painel/cursos_dashboard.html', contexto)





@login_required
@permission_required("alunos.add_curso", raise_exception=True)
def cursos_criar(request):
    if request.method == "POST":
        form = CursoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('alunos:painel_cursos')
    else: 
        form = CursoForm()
    contexto = {"form" : form,
        "titulo_pagina" : "Novo curso"}
    return render(request, "alunos/curso_form.html", contexto)


@login_required
@permission_required("alunos.change_curso", raise_exception=True)
def cursos_editar(request, pk):
    curso = get_object_or_404(Curso,pk=pk)
    
    
    if request.method == "POST":
        form = CursoForm(request.POST, instance=curso)

        if form.is_valid():
            form.save()
            return redirect('alunos:painel_cursos')
    else: 
        form = CursoForm(instance=curso)
    contexto = {"form" : form,
                    "titulo_pagina" : "Editar curso"}
    return render(request, "alunos/curso_form.html", contexto)



@login_required
@permission_required("alunos.delete_curso", raise_exception=True)
def cursos_deletar(request,pk):

    curso = get_object_or_404(Curso,pk=pk)
    
    
    if request.method == "POST":
        curso.delete()
        return redirect('alunos:painel_cursos')

   
    return render(request, "alunos/curso_confirmar_exclusao.html")