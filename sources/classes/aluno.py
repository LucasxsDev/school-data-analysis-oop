"""Dados de um aluno e a impressão desses dados no terminal."""

from rich.console import Console

# Usado por __getstate__ para imprimir o aluno com cor.
console = Console()


class Aluno:
    """Representa um aluno com id, nome, ano de nascimento, curso e CR."""

    def __init__(self, aluno_id, nome, nascimento, curso, cr):
        """Guarda os dados recebidos nos atributos do aluno.

        Recebe o id, o nome, o ano de nascimento, o curso e o CR.
        Não valida esses valores.
        """
        self.aluno_id = aluno_id
        self.nome = nome
        self.nascimento = nascimento
        self.curso = curso
        self.cr = cr

    def mostrar_aluno(self):
        """Imprime no terminal os dados deste aluno.

        O nome __getstate__ é reservado pelo módulo pickle, que espera
        um estado para salvar o objeto. Aqui o método só imprime.
        Não recebe outros dados e devolve None.
        """
        console.print(f'''
---------------------------------
[purple]Aluno[/]: {self.aluno_id}
[purple]Nome[/]: {self.nome}
[purple]Nascimento[/]: {self.nascimento}
[purple]Curso[/]: {self.curso}
[purple]CR[/]: {self.cr}
---------------------------------
                      ''')
