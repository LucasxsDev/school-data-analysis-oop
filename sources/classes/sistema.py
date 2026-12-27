#-----------------------------------------------------------------------------------------------------#
from classes import Aluno
#imports----------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#

#var--------------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#

#objects----------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#
class Sistema:
    """atributo de classe que guarda os alunos cadastrados.
    obs: já possui alunos para teste."""
    alunos = [
        Aluno(1, 'Ana Souza', 2003, 'Engenharia de Software', 4.6),
        Aluno(2, 'Eduardo', 2001, 'Ciência da Computação', 6.4),
        Aluno(3, 'Carla Mendes', 2004, 'Análise de Sistemas', 9.1),
             ] 

    def adicionar_alunos(self, id, nome, nascimento, curso, cr):
        self.alunos.append(Aluno(id, nome, nascimento, curso, cr))


    def excluir_aluno(self, nome):
        #função utilizada para procurar o aluno específico.
        for aluno in self.alunos:
            if nome.lower().strip() == aluno.nome.lower().strip():
                self.alunos.remove(aluno)

    
    def atualizar_cr(self, nome, cr):
        for aluno in self.alunos:
            if nome.lower().strip() == aluno.nome.lower().strip():
                aluno.cr = cr

    
    def buscar_aluno(self, nome):
        for aluno in self.alunos:
            if nome.lower().strip() == aluno.nome.lower().strip():
                return Aluno.__getstate__(aluno)
            
            
        
    
    