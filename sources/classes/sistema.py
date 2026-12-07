class Sistema:
    def __init__(self):
        self.alunos = []
        
    def adicionar_alunos(self, id, nome, ano, curso, cr):
        self.id = id
        self.nome = nome
        self.nascimento = ano
        self.curso = curso
        self.cr = cr
        self.alunos.append([self.id, self.nome, self.nascimento, self.curso, self.cr])
        return None
        
    def excluir_aluno(self, nome):
        c = 0
        for v in self.alunos:
            if nome.lower().strip() == self.alunos.lower().strip():
                self.alunos[c] = ''
        c + 1
        return None
    
    
    