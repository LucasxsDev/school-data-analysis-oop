from rich import print
from rich.panel import Panel
from rich.table import Table
def apresentar_sistema():
    conteudo = '[green]1[/] - [white]Cadastrar novo aluno :memo:[/] '
    conteudo += '\n[green]2[/] - [white]Listar alunos :clipboard:[/] '
    conteudo += '\n[green]3[/] - [white]Buscar aluno por nome :magnifying_glass_tilted_left:[/] '
    conteudo += '\n[green]4[/] - [white]Atualizar CR do aluno :counterclockwise_arrows_button:[/] '
    conteudo += '\n[green]5[/] - [white]Excluir aluno :cross_mark:[/] '
    conteudo += '\n[red]6[/] - [white]Sair do sistema :door:[/] '
    painel = Panel(conteudo, 
                   title='[white] - SISTEMA ESCOLAR - [/]',
                   subtitle='- Escolha uma das opções -',
                   style='purple')
    return painel
print(apresentar_sistema())

def apresentar_listagem():
    pass