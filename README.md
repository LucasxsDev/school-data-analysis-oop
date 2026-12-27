# Sistema Escolar

Programa de terminal para cadastrar alunos e consultar o CR de cada um. O código é organizado em classes e a tela usa a biblioteca [rich](https://github.com/Textualize/rich).

Os dados ficam na memória. Ao fechar o programa, os alunos cadastrados naquela execução são descartados e a lista volta a ter os três alunos de exemplo.

## Funcionalidades

O menu tem seis opções:

1. **Cadastrar aluno** — pede id, nome, ano de nascimento, curso e CR.
2. **Listar alunos** — mostra uma tabela. O CR fica vermelho abaixo de 5, amarelo de 5 até menos de 7, e verde de 7 para cima.
3. **Buscar aluno por nome** — mostra os dados do primeiro aluno com aquele nome.
4. **Atualizar CR** — troca o CR de todos os alunos com aquele nome.
5. **Excluir aluno** — remove o aluno com aquele nome enquanto percorre a lista. Dois nomes iguais em sequência podem deixar o segundo cadastrado.
6. **Sair**.

Regras que o programa aplica na digitação:

- A opção do menu precisa ser um número de 1 a 6.
- O id passa por dois laços. O primeiro pede um id que ainda não exista. O segundo pede um número de 0 a 1000. Um id digitado só no segundo laço não volta a ser comparado com a lista.
- Nome e curso são recusados quando o texto inteiro é feito de dígitos. Texto vazio e texto só com espaços passam.
- O ano de nascimento precisa estar entre 1900 e o ano atual, os dois inclusive.
- O CR precisa ser um número de 0 a 10, com ponto. Um valor como `8,5` interrompe a tentativa.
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
    │   ├── __init__.py      # disponibiliza Aluno e Sistema
    │   ├── aluno.py         # classe Aluno
    │   └── sistema.py       # classe Sistema e a lista de alunos
    ├── interface/
    │   ├── __init__.py      # disponibiliza as funções de tela
    │   └── menu.py          # painel do menu e tabela de alunos
    └── utils/
        ├── __init__.py      # disponibiliza tracos e espaco
        └── linhas.py        # linha de traços e linha em branco
```

- `sources/main.py` cria um `Sistema`, mostra o menu e chama o método de cada opção.
- `sources/classes/` guarda os dados e as operações de cadastro, busca, atualização e exclusão.
- `sources/interface/` cuida do que aparece na tela.
- `sources/utils/` reúne a linha de traços e a linha em branco usadas no menu.
- Os `__init__.py` permitem escrever `from classes import Sistema`, por exemplo.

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

Durante uma pergunta, `Ctrl+C` encerra o programa e mostra a despedida. A opção 6 também encerra. `Ctrl+C` fora dessas perguntas, por exemplo enquanto a tabela está na tela, mostra a interrupção do Python.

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

`Sistema` guarda uma lista de objetos `Aluno`. Buscar, atualizar o CR e excluir percorrem `self.alunos` e comparam o nome.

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

## Pontos para corrigir

Estes comportamentos estão no código hoje. A documentação descreve cada um. A lógica ainda não foi alterada.

### 1. Um id já usado pode passar na segunda pergunta

Em `sources/main.py`, o cadastro faz duas perguntas separadas. A primeira recusa um id que já existe. A segunda recusa um id fora de 0 a 1000. Quando alguém erra a faixa e digita de novo, a segunda pergunta não consulta a lista.

Exemplo, com a Ana já usando o id 1: digitar `1`, depois `2000`, depois `1` de novo. O último `1` está na faixa, então o cadastro aceita outro aluno com o id da Ana.

Caminho para corrigir: um único `while` em que cada número esteja entre 0 e 1000 e ainda não exista na lista.

### 2. O mesmo nome segue uma regra diferente em cada opção

O cadastro permite dois alunos com o mesmo nome. Em `sources/classes/sistema.py`:

- `buscar_aluno` mostra só o primeiro.
- `atualizar_cr` segue o `for` até o fim e troca o CR de todos os alunos com aquele nome.
- `excluir_aluno` apaga o aluno dentro do `for`. O item seguinte é pulado, então dois nomes iguais em sequência deixam o segundo na lista.

Caminho para corrigir, mantendo o menu por nome: recusar nome repetido no cadastro e parar o `for` ao encontrar o aluno. Para permitir homônimos, busca, atualização e exclusão precisam pedir o id.

### 3. Lista vazia prende buscar, atualizar e excluir

Em `sources/main.py`, o `while` dessas três opções só termina quando o nome existe. Depois de apagar os três alunos de exemplo, nenhum nome existe. `Ctrl+C` fecha o programa em vez de voltar ao menu.

Caminho para corrigir: se `sistema.alunos` estiver vazio, avisar e voltar ao menu.

### 4. Há dois objetos Sistema, e a lista é da classe

`sources/main.py` cria um `Sistema()` para as operações. `sources/interface/menu.py` cria outro para a tabela. A listagem vê o cadastro porque `alunos` está no corpo da classe. Os objetos são diferentes e a lista é a mesma.

Caminho para corrigir: criar a lista dentro de `__init__` e usar um único objeto `Sistema`, criado em `main.py` e entregue às funções do menu.

### 5. `__getstate__` imprime o aluno

Em `sources/classes/aluno.py`, `__getstate__` imprime os dados e devolve `None`. Esse nome é reservado pelo `pickle`, que serve para salvar objetos e espera receber um estado. `buscar_aluno` chama esse método pela impressão. A classe que guarda os dados também desenha a tela.

Caminho para corrigir: um método `mostrar` em `Aluno`, chamado por `buscar_aluno`.

### 6. Nome e curso vazios passam

Em `sources/main.py`, `isnumeric()` só reconhece texto feito inteiramente de dígitos. `""` e `"   "` passam. Na busca, os espaços das pontas saem, e os dois textos viram o mesmo nome vazio.

Caminho para corrigir: depois de `strip()`, recusar o texto vazio e continuar recusando texto feito só de números.

## Próximos passos

- Salvar e carregar os alunos em arquivo.
- Separar os alunos em turmas.
- Guardar notas além do CR único.
- Calcular médias e outras estatísticas.
- Registrar a biblioteca `rich` em um `requirements.txt`.
