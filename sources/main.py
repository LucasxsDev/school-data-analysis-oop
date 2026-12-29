"""Menu do sistema escolar: lê o que o usuário digita e chama o Sistema."""

from interface import apresentar_listagem, apresentar_sistema
from classes import Sistema
from utils import tracos, espaco, console
from datetime import date

# Atende cadastro, busca, atualização e exclusão.
sistema = Sistema()

def main():
    """Repete o menu até a opção 6 ou até o usuário pressionar Ctrl+C.

    Não recebe dados e não devolve nada.
    """
    while True:
        apresentar_sistema()
        try:
            # Separa visualmente a pergunta do painel do menu.
            tracos()
            escolha = int(console.input('[purple]Escolha sua opção[/]: '))
            tracos()
            # Aceita somente as opções 1, 2, 3, 4, 5 e 6.
            while escolha < 1 or escolha > 6:
                console.print('[red]Coloque uma das opções possíveis[/].')
                apresentar_sistema()
                tracos()
                escolha = int(console.input('[purple]Escolha sua opção[/]: '))
                tracos()

        except ValueError:
            # int() falha quando o texto não é um número inteiro.
            tracos()
            console.print('[red]Coloque um valor possível[/].')
            tracos()
            continue

        except KeyboardInterrupt:
            # Ctrl+C encerra o programa. O break sai deste while.
            escolha = None
        # Não roda no Ctrl+C: o break acima já saiu do while.
            if escolha is None:
                break

        # Opção 1 — cadastrar um aluno.
        if escolha == 1:
            try:
                aluno_id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                # Recusa um id que já está na lista.
                while True:
                    while aluno_id in [aluno.aluno_id for aluno in sistema.alunos]:
                        console.print('[red]Esse ID já está sendo utilizado[/].')
                        aluno_id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                    # Recusa id menor que 0 ou maior que 1000.
                    # Para mudar a faixa, altere estas duas comparações.
                    while aluno_id < 0 or aluno_id > 1000:
                        console.print('[red]Digite um número entre 0 e 1000[/].')
                        aluno_id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                    if 0 < aluno_id < 1000 and aluno_id not in [aluno.aluno_id for aluno in sistema.alunos]:
                        break
                tracos()

            except ValueError:
                tracos()
                console.print('[red]Coloque um valor possível[/].')
                tracos()
                continue

            except KeyboardInterrupt:
                escolha = None
                if escolha is None:
                    break

            try:
                nome = console.input('[purple]Digite o nome do aluno[/]: ')
                # Enquanto o nome, sem espaços, não tiver somente letras não passa.
                while not nome.replace(' ', '').isalpha():
                    console.print('[red]Digite um nome correto[/].')
                    nome = console.input('[purple]Digite nome do aluno[/]: ')
                tracos()

            except KeyboardInterrupt:
                escolha = None
                if escolha is None:
                    break

            try:
                nascimento = int(console.input('[purple]Digite o ano de nascimento do aluno[/]: '))
                # Aceita de 1900 até o ano atual, inclusive.
                while nascimento < 1900 or nascimento > date.today().year:
                    console.print('[red]Digite uma data correta[/].')
                    nascimento = int(console.input('[purple]Digite o ano de nascimento do aluno[/]: '))
                tracos()

            except ValueError:
                tracos()
                console.print('[red]Coloque um valor possível[/].')
                tracos()
                continue

            except KeyboardInterrupt:
                escolha = None
                if escolha is None:
                    break

            try:
                curso = console.input('[purple]Digite o curso do aluno[/]: ')
                # Mesma regra do nome.
                while not curso.replace(' ', '').isalpha():
                    console.print('[red]Digite o nome do curso corretamente[/].')
                    curso = console.input('[purple]Digite o curso do aluno[/]: ')
                tracos()

            except KeyboardInterrupt:
                escolha = None
                if escolha is None:
                    break

            try:
                cr = float(console.input('[purple]Digite o CR do aluno[/]: ').replace(',', '.'))
                # Aceita de 0 a 10. Um valor como 8,5 gera ValueError
                # e abandona o id, o nome, o ano e o curso já digitados.
                while cr < 0 or cr > 10:
                    console.print('[red]Digite um valor entre 0 e 10[/].')
                    cr = float(console.input('[purple]Digite o CR do aluno[/]: ').replace(',', '.'))
                tracos()
                sistema.adicionar_aluno(aluno_id, nome, nascimento, curso, cr)

            except ValueError:
                tracos()
                console.print('[red]Coloque um valor possível[/].')
                tracos()
                continue

            except KeyboardInterrupt:
                escolha = None
                if escolha is None:
                    break

        # Opção 2 — mostrar a tabela. Ela usa o Sistema() de menu.py.
        if escolha == 2:
            # Testa se possuem alunos cadastrados.
            if sistema.alunos == []:
                console.print('[red]Não há alunos cadastrados[/].')
                tracos()
            else:
                espaco()
                apresentar_listagem(sistema)
                espaco()
                

        # Opção 3 — buscar pelo nome e mostrar os dados.
        if escolha == 3:
            if sistema.alunos == []:
                console.print('[red]Não há alunos cadastrados[/].')
                tracos()
            else:
                try:
                    nome = console.input('[purple]Digite o nome do aluno[/]: ')
                    while not nome.replace(' ', '').isalpha():
                        console.print('[red]Digite um nome correto[/].')
                        nome = console.input('[purple]Digite nome do aluno[/]: ')
                    # Ignora maiúsculas e espaços nas pontas.
                    # Com a lista vazia, este while não tem saída além do Ctrl+C.
                    while nome.lower().strip() not in [aluno.nome.lower().strip() for aluno in sistema.alunos]:
                        tracos()
                        console.print('[red]Nome não encontrado[/].')
                        tracos()
                        nome = console.input('[purple]Digite o nome do aluno[/]: ')
                    tracos()
                
                except KeyboardInterrupt:
                    escolha = None
                    if escolha is None:
                        break
                
                try:
                    while True:
                        aluno_id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                        #V isualiza se existe alguém com esse ID e esse nome também.
                        if any(aluno.aluno_id == aluno_id and aluno.nome.lower().strip() == nome.lower().strip()
                            for aluno in sistema.alunos):
                            break
                        console.print('[red]ID não encontrado ou não pertence a esse aluno[/].')
                    tracos()
                    sistema.buscar_aluno(nome)
                    
                except ValueError:
                    tracos()
                    console.print('[red]Coloque um valor possível[/].')
                    tracos()
                    continue

                except KeyboardInterrupt:
                    escolha = None
                    if escolha is None:
                        break

        # Opção 4 — trocar o CR de quem tiver o nome informado.
        if escolha == 4:
            if sistema.alunos == []:
                console.print('[red]Não há alunos cadastrados[/].')
                tracos()
            else:
                try:
                    nome = console.input('[purple]Digite o nome do aluno[/]: ')
                    while not nome.replace(' ', '').isalpha():
                        console.print('[red]Digite um nome correto[/].')
                        nome = console.input('[purple]Digite nome do aluno[/]: ')
                    while nome.lower().strip() not in [aluno.nome.lower().strip() for aluno in sistema.alunos]:
                        tracos()
                        console.print('[red]Nome não encontrado[/].')
                        tracos()
                        nome = console.input('[purple]Digite o nome do aluno[/]: ')
                    tracos()

                except KeyboardInterrupt:
                    escolha = None
                    if escolha is None:
                        break
                
                try:
                    while True:
                        aluno_id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                        if any(aluno.aluno_id == aluno_id and aluno.nome.lower().strip() == nome.lower().strip()
                            for aluno in sistema.alunos):
                            break
                        console.print('[red]ID não encontrado ou não pertence a esse aluno[/].')
                    tracos()
                    
                except ValueError:
                    tracos()
                    console.print('[red]Coloque um valor possível[/].')
                    tracos()
                    continue

                except KeyboardInterrupt:
                    escolha = None
                    if escolha is None:
                        break

                try:
                    cr_novo = float(console.input('[purple]Digite o novo CR[/]: ').replace(',', '.'))
                    while cr_novo < 0 or cr_novo > 10:
                        console.print('[red]Digite um valor entre 0 e 10[/].')
                        cr_novo = float(console.input('[purple]Digite o novo CR[/]: ').replace(',', '.'))
                    sistema.atualizar_cr(nome, cr_novo)

                except ValueError:
                    tracos()
                    console.print('[red]Coloque um valor possível[/].')
                    tracos()
                    continue

                except KeyboardInterrupt:
                    escolha = None
                    if escolha is None:
                        break

        # Opção 5 — apagar o aluno com o nome informado.
        if escolha == 5:
            if sistema.alunos == []:
                console.print('[red]Não há alunos cadastrados[/].')
                tracos()
            else:
                try:
                    nome = console.input('[purple]Digite o nome do aluno[/]: ')
                    while not nome.replace(' ', '').isalpha():
                        console.print('[red]Digite um nome correto[/].')
                        nome = console.input('[purple]Digite nome do aluno[/]: ')
                    while nome.lower().strip() not in [aluno.nome.lower().strip() for aluno in sistema.alunos]:
                        tracos()
                        console.print('[red]Nome não encontrado[/].')
                        tracos()
                        nome = console.input('[purple]Digite o nome do aluno[/]: ')
                    tracos()

                except KeyboardInterrupt:
                    escolha = None
                    if escolha is None:
                        break
                
                try:
                    while True:
                        aluno_id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                        if any(aluno.aluno_id == aluno_id and aluno.nome.lower().strip() == nome.lower().strip()
                            for aluno in sistema.alunos):
                            break
                        console.print('[red]ID não encontrado ou não pertence a esse aluno[/].')
                    sistema.excluir_aluno(nome)
                    tracos()
                    
                except ValueError:
                    tracos()
                    console.print('[red]Coloque um valor possível[/].')
                    tracos()
                    continue

                except KeyboardInterrupt:
                    escolha = None
                    if escolha is None:
                        break

        # Opção 6 — sair. A despedida fica depois do while.
        if escolha == 6:
            break
        
    console.print('[purple]\nMuito obrigado pelo teste[/]!')
    tracos()

if __name__ == '__main__':
    main()