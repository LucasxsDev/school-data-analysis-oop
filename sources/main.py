#-----------------------------------------------------------------------------------------------------#
from interface import apresentar_listagem, apresentar_sistema
from classes import Sistema
from utils import tracos, espaco
from rich.console import Console
from datetime import date
#imports----------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#

#var--------------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#
#objeto criado para controle do meu sistema.
sistema = Sistema()
#permite mais funcionalidades para os comandos de entrada e saída.
console = Console()
#objects----------------------------------------------------------------------------------------------#

#-----------------------------------------------------------------------------------------------------#
#Função principal do sistema, permitindo que ele só rode diretamente na file __main__.  
def main():
    while True:
        apresentar_sistema()
        try:
            #Serve para separar os comandos de entrada e saida do sistema.
            tracos()
            escolha = int(console.input('[purple]Escolha sua opção[/]: '))
            tracos()
            #Obriga o usuário a digitar apenas os valores permitidos.
            while escolha < 1 or escolha > 6:
                console.print('[red]Coloque uma das opções possíveis[/].')
                apresentar_sistema()
                tracos()
                escolha = int(console.input('[purple]Escolha sua opção[/]: '))
                tracos()
                
        except ValueError:
            tracos()
            console.print('[red]Coloque um valor possível[/].')
            tracos()
            continue
        
        except KeyboardInterrupt:
            #escolha = None mostra para o meu programa que o sistema foi interrompido.
            escolha = None
            break
        if escolha == None:
            break
#Possíveis escolhas do usuário------------------------------------------------------------------------------------------------------------------------------#
        if escolha == 1:
            try:
                id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                #Obriga o usuáario a colocar apenas ID que não foi utilizado.
                while id in [aluno.id for aluno in sistema.alunos]:
                    console.print('[red]Esse ID já está sendo utilizado[/].')
                    id = int(console.input('[purple]Digite o ID do aluno[/]: '))     
                #Verifica se o ID está entre 0 e 1000. Valor modificável.
                while id < 0 or id > 1000:
                    console.print('[red]Digite um número entre 0 e 1000[/].')
                    id = int(console.input('[purple]Digite o ID do aluno[/]: '))
                tracos()
                
            except ValueError:
                tracos()
                console.print('[red]Coloque um valor possível[/].')
                tracos()
                continue
        
            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break
 
            try:
                nome = console.input('[purple]Digite o nome do aluno[/]: ')
                #verifica se o nome do aluno é um nome válido.
                while nome.isnumeric():
                    console.print('[red]Digite um nome correto[/].')
                    nome = console.input('[purple]Digite nome do aluno[/]: ')
                tracos()
        
            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break

            try: 
                nascimento = int(console.input('[purple]Digite o ano de nascimento do aluno[/]: '))
                #Verifica se o nascimento condiz com a data atual.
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
                break
            if escolha == None:
                break       

            try: 
                curso = console.input('[purple]Digite o curso do aluno[/]: ')
                while curso.isnumeric():
                    console.print('[red]Digite o nome do curso corretamente[/].')
                    curso = console.input('[purple]Digite o curso do aluno[/]: ')
                tracos()

            except ValueError:
                tracos()
                console.print('[red]Coloque um valor possível[/].')
                tracos()
                continue
            
            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break     

            try: 
                cr = float(console.input('[purple]Digite o CR do aluno[/]: '))
                #Verifica se o CR está entre 0 e 10, não deixando passar valores maiores ou negativos.
                while cr < 0 or cr > 10:
                    console.print('[red]Digite um valor entre 0 e 10[/].')
                    cr = float(console.input('[purple]Digite o CR do aluno[/]: '))
                tracos()
                sistema.adicionar_alunos(id, nome, nascimento, curso, cr)
            
            except ValueError:
                tracos()
                console.print('[red]Coloque um valor possível[/].')
                tracos()
                continue
            
            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break  

        if escolha == 2:
            espaco()
            apresentar_listagem()
            espaco()

        if escolha == 3:
            try:
                nome = console.input('[purple]Digite o nome do aluno[/]: ')
                while nome.isnumeric():
                    console.print('[red]Digite um nome correto[/].')
                    nome = console.input('[purple]Digite nome do aluno[/]: ')
                #Verifica se o nome digitado está contido em alunos, evitando erros de valor e saidas vazias.
                while nome.lower().strip() not in [aluno.nome.lower().strip() for aluno in sistema.alunos]:
                    tracos()
                    console.print(f'[red]Nome não encontrado[/].')
                    tracos()
                    nome = console.input('[purple]Digite o nome do aluno[/]: ')
                tracos()
                sistema.buscar_aluno(nome)
        
            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break

        if escolha == 4:
            try:
                nome = console.input('[purple]Digite o nome do aluno[/]: ')
                while nome.isnumeric():
                    console.print('[red]Digite um nome correto[/].')
                    nome = console.input('[purple]Digite nome do aluno[/]: ')
                while nome.lower().strip() not in [aluno.nome.lower().strip() for aluno in sistema.alunos]:
                    tracos()
                    console.print(f'[red]Nome não encontrado[/].')
                    tracos()
                    nome = console.input('[purple]Digite o nome do aluno[/]: ')
                tracos()
        
            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break
        
            try: 
                cr_novo = float(console.input('[purple]Digite o novo CR[/]: '))
                while cr_novo < 0 or cr_novo > 10:
                    console.print('[red]Digite um valor entre 0 e 10[/].')
                    cr_novo = float(console.input('[purple]Digite o novo CR[/]: '))
                sistema.atualizar_cr(nome, cr_novo)
    
            except ValueError:
                tracos()
                console.print('[red]Coloque um valor possível[/].')
                tracos()
                continue
        
            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break        

        if escolha == 5:
            try:
                nome = console.input('[purple]Digite o nome do aluno[/]: ')
                while nome.isnumeric():
                    console.print('[red]Digite um nome correto[/].')
                    nome = console.input('[purple]Digite nome do aluno[/]: ')
                while nome.lower().strip() not in [aluno.nome.lower().strip() for aluno in sistema.alunos]:
                    tracos()
                    console.print(f'[red]Nome não encontrado[/].')
                    tracos()
                    nome = console.input('[purple]Digite o nome do aluno[/]: ')
                tracos()
                sistema.excluir_aluno(nome)

            except KeyboardInterrupt:
                escolha = None
                break
            if escolha == None:
                break

        if escolha == 6:
            break

#-----------------------------------------------------------------------------------------------------------------------------------------------------------#
    espaco()
    console.print('[purple]\nMuito obrigado pelo teste[/]!')
    tracos()
if __name__ == '__main__':
    main()