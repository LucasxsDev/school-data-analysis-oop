# Sistema Escolar

Programa de terminal para cadastrar alunos e consultar o CR de cada um. O código é organizado em classes e a tela usa a biblioteca [rich](https://github.com/Textualize/rich).

Os dados ficam na memória. Ao fechar o programa, os alunos cadastrados naquela execução são descartados e a lista volta a ter os três alunos de exemplo.

## Funcionalidades

O menu tem seis opções:

1. **Cadastrar aluno** — pede id, nome, ano de nascimento, curso e CR.
2. **Listar alunos** — mostra uma tabela. O CR fica vermelho abaixo de 5, amarelo de 5 até menos de 7, e verde de 7 para cima.
3. **Buscar aluno por nome** — mostra os dados do primeiro aluno com aquele nome.
4. **Atualizar CR** — troca o CR do primeiro aluno com aquele nome.
5. **Excluir aluno** — remove o primeiro aluno com aquele nome.
6. **Sair**.

Regras que o programa aplica na digitação:

- A opção do menu precisa ser um número de 1 a 6.
- O id precisa ser um número inteiro de 0 a 1000 e ainda não usado.
- Nome e curso não podem ser feitos só de dígitos.
- O ano de nascimento precisa estar entre 1900 e o ano atual.
- O CR precisa ser um número de 0 a 10.
- Na busca, na atualização e na exclusão, o nome precisa existir. A comparação ignora maiúsculas, minúsculas e espaços nas pontas.

Ao abrir, a lista já contém:

| ID | Nome          | Nascimento | Curso                    | CR  |
|----|---------------|------------|--------------------------|-----|
| 1  | Ana Souza     | 2003       | Engenharia de Software   | 4.6 |
| 2  | Eduardo       | 2001       | Ciência da Computação    | 6.4 |
| 3  | Carla Mendes  | 2004       | Análise de Sistemas      | 9.1 |

## Tecnologias

- Python 3
- [rich](https://github.com/Textualize/rich), para o painel do menu, as cores e a tabela

## Estrutura de pastas

```text
school-data-analysis-oop/
├── LICENSE
├── README.md
├── .gitignore
└── sources/
    ├── main.py              # menu e leitura do que o usuário digita
    ├── classes/
    │   ├── __init__.py      # exporta Aluno e Sistema
    │   ├── aluno.py         # classe Aluno
    │   └── sistema.py       # classe Sistema e a lista de alunos
    ├── interface/
    │   ├── __init__.py      # exporta as funções de tela
    │   └── menu.py          # painel do menu e tabela de alunos
    └── utils/
        ├── __init__.py      # exporta tracos e espaco
        └── linhas.py        # linha de traços e linha em branco
```

- `sources/main.py` cria um `Sistema`, mostra o menu e chama o método de cada opção.
- `sources/classes/` guarda os dados e as operações de cadastro, busca, atualização e exclusão.
- `sources/interface/` só cuida do que aparece na tela.
- `sources/utils/` reúne impressões pequenas usadas no fluxo do menu.
- Os `__init__.py` permitem importar o pacote com `from classes import Sistema`, por exemplo.

## Como instalar e executar

É preciso ter Python 3 instalado. No Linux, o comando costuma ser `python3`. No Windows, `python` ou `py`.

### Linux

```bash
cd school-data-analysis-oop
python3 -m pip install rich
python3 sources/main.py
```

### Windows (PowerShell)

```powershell
cd school-data-analysis-oop
python -m pip install rich
python sources/main.py
```

Também funciona entrar na pasta `sources` e rodar `python main.py` (ou `python3 main.py` no Linux). O Python coloca essa pasta no caminho de importação, e os `import` de `classes`, `interface` e `utils` dependem disso.

Para encerrar no meio de uma digitação, use `Ctrl+C`. O programa se despede e termina. A opção 6 também encerra.

## Conceitos de POO aplicados

### Classe e objeto

`Aluno` é a classe. Cada aluno cadastrado é um objeto com os próprios dados. O trecho abaixo está em `sources/classes/aluno.py`:

```python
def __init__(self, id, nome, nascimento, curso, cr):
    self.id = id
    self.nome = nome
    self.nascimento = nascimento
    self.curso = curso
    self.cr = cr
```

`self.id` e `self.nome` são atributos daquele objeto. Dois alunos podem ter cursos diferentes sem um alterar o outro.

### Métodos

Um método é uma ação da classe. `Sistema.adicionar_alunos`, em `sources/classes/sistema.py`, cria um `Aluno` e coloca esse objeto na lista:

```python
def adicionar_alunos(self, id, nome, nascimento, curso, cr):
    self.alunos.append(Aluno(id, nome, nascimento, curso, cr))
```

O menu em `main.py` lê o teclado e chama esse método. A classe fica responsável por guardar o aluno.

### Composição

`Sistema` contém objetos `Aluno`. O sistema não herda de aluno: ele guarda alunos e opera sobre eles. Buscar, atualizar o CR e excluir percorrem `self.alunos` e comparam o nome.

### Atributo de classe

`alunos` foi definido direto no corpo de `Sistema`, fora de um `__init__`. Por isso a lista pertence à classe, e não a um objeto só. O trecho está em `sources/classes/sistema.py`:

```python
class Sistema:
    alunos = [
        Aluno(1, 'Ana Souza', 2003, 'Engenharia de Software', 4.6),
        Aluno(2, 'Eduardo', 2001, 'Ciência da Computação', 6.4),
        Aluno(3, 'Carla Mendes', 2004, 'Análise de Sistemas', 9.1),
    ]
```

`main.py` e `interface/menu.py` fazem cada um `Sistema()`. São dois objetos, e os dois usam essa mesma lista. É assim que a opção de listar enxerga um aluno cadastrado na opção 1.

## Próximos passos

- Salvar e carregar os alunos em arquivo.
- Separar os alunos em turmas.
- Guardar notas além do CR único.
- Calcular médias e outras estatísticas.
- Registrar a biblioteca `rich` em um `requirements.txt`.
