"""Painel do menu e tabela de alunos."""

from classes import Sistema
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Segundo objeto Sistema. A lista é a mesma de main.py
# porque alunos foi definido na classe, não em cada objeto.
sistema = Sistema()
console = Console()


def apresentar_sistema():
    """Imprime o painel do menu com as opções de 1 a 6.

    Não recebe dados e não devolve nada.
    """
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
    console.print(painel)


def apresentar_listagem():
    """Imprime a tabela dos alunos cadastrados.

    O CR aparece em vermelho abaixo de 5, em amarelo de 5 até menos
    de 7, e em verde de 7 para cima.
    Não recebe dados e não devolve nada.
    """
    tabela = Table(title=' ~~~~ [white]LISTAGEM DE ALUNOS[/] ~~~~ ',
                   width=70,
                   style='purple'
                   )
    tabela.add_column('ID', justify='left')
    tabela.add_column('Nome', justify='left')
    tabela.add_column('Nascimento', justify='left')
    tabela.add_column('Curso', justify='left')
    tabela.add_column('CR', justify='center')
    # Cada linha sai dos atributos de um objeto Aluno.
    for aluno in sistema.alunos:
        nota = aluno.cr
        if nota < 5:
            nota = f'[red]{aluno.cr}[/]'
        elif nota >= 5 and nota < 7:
            nota = f'[yellow]{aluno.cr}[/]'
        else:
            nota = f'[green]{aluno.cr}[/]'
        tabela.add_row(str(aluno.aluno_id), aluno.nome, str(aluno.nascimento), aluno.curso, nota)
    console.print(tabela)
