"""Operações de cadastro, busca, atualização e exclusão dos alunos."""

from classes import Aluno


class Sistema:
    """Controla os alunos enquanto o programa está aberto.

    A lista alunos pertence à classe. Todos os objetos Sistema
    compartilham essa mesma lista. Ela já começa com três alunos
    de exemplo.
    """

    alunos = [
        Aluno(1, 'Ana Souza', 2003, 'Engenharia de Software', 4.6),
        Aluno(2, 'Eduardo', 2001, 'Ciência da Computação', 6.4),
        Aluno(3, 'Carla Mendes', 2004, 'Análise de Sistemas', 9.1),
             ]

    def adicionar_aluno(self, aluno_id, nome, nascimento, curso, cr):
        """Adiciona um aluno ao final da lista.

        Recebe o id, o nome, o ano de nascimento, o curso e o CR.
        Não devolve nada. Não confere id repetido nem faixa de CR:
        essa conferência fica no menu.
        """
        self.alunos.append(Aluno(aluno_id, nome, nascimento, curso, cr))

    def excluir_aluno(self, nome):
        """Remove alunos cujo nome coincide com o texto informado.

        Recebe o nome. A comparação ignora maiúsculas e espaços nas pontas.
        Não devolve nada.
        """
        # Remove o aluno dentro do for. O próximo item da lista é pulado,
        # então dois nomes iguais em sequência deixam o segundo na lista.
        for aluno in self.alunos:
            if nome.lower().strip() == aluno.nome.lower().strip():
                self.alunos.remove(aluno)

    def atualizar_cr(self, nome, cr):
        """Troca o CR de cada aluno com o nome informado.

        Recebe o nome e o novo CR. O for segue até o fim, então todos
        os alunos com esse nome recebem o valor. Não devolve nada.
        """
        for aluno in self.alunos:
            if nome.lower().strip() == aluno.nome.lower().strip():
                aluno.cr = cr

    def buscar_aluno(self, nome):
        """Mostra o primeiro aluno cujo nome coincide com o texto informado.

        Recebe o nome. A comparação ignora maiúsculas e espaços nas pontas.
        Devolve None. __getstate__ imprime os dados e também devolve None.
        Se ninguém tiver esse nome, o método só devolve None.
        """
        for aluno in self.alunos:
            if nome.lower().strip() == aluno.nome.lower().strip():
                return Aluno.mostrar_aluno(aluno)
