#-----------------------------------------------------------------------------------------------------#
from classes import Sistema 
from rich import print
from rich.panel import Panel
from rich.table import Table


#imports----------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#
#var--------------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#
sistema = Sistema()
#objects----------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#

def apresentar_sistema():
    """Interface pública do sistema."""
    conteudo = '[green]1[/] - [white]Cadastrar novo aluno :memo:[/] '
    conteudo += '\n[green]2[/] - [white]Listar alunos :clipboard:[/] '
    conteudo += '\n[green]3[/] - [white]Buscar aluno por nome :magnifying_glass_tilted_left:[/] '
    conteudo += '\n[green]4[/] - [white]Atualizar CR do aluno :counterclockwise_arrows_button:[/] '
    conteudo += '\n[green]5[/] - [white]Excluir aluno :cross_mark:[/] '
    conteudo += '\n[red]6[/] - [white]Sair do sistema :door:[/] '
    painel = Panel(conteudo, 
                   title='[white] - SISTEMA ESCOLAR - [/]',
                   subtitle='- Escolha uma das opções -',
                   style='purple',
                   width=50)
    print(painel)


def apresentar_listagem():
    """Tabela com os alunos listados."""
    tabela = Table(title=' ~~~~ [white]LISTAGEM DE ALUNOS[/] ~~~~ ',
                   width=70,
                   style='purple'
                   )
    tabela.add_column('ID', justify='left')
    tabela.add_column('Nome', justify='left')
    tabela.add_column('Nascimento', justify='left')
    tabela.add_column('Curso', justify='left')
    tabela.add_column('CR', justify='center')  
    #preenchimento das colunas com os atribútos de cada objeto aluno.
    for aluno in sistema.alunos:
        tabela.add_row(str(aluno.id), aluno.nome, str(aluno.nascimento), aluno.curso, str(aluno.cr))  
    print(tabela)
