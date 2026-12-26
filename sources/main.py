#-----------------------------------------------------------------------------------------------------#
from interface import apresentar_listagem, apresentar_sistema
from classes import Sistema, Aluno
from utils import tracos, espaco
from rich.console import Console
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
            pass
        
        if escolha == 2:
            print()
            apresentar_listagem()
            print()
        
        if escolha == 3:
            try:
                nome = console.input('[purple]Digite o nome do aluno[/]: ')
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
            pass
        
        if escolha == 5:
            pass
        
        if escolha == 6:
            break
        
    espaco()
    console.print('[purple]\nMuito obrigado pelo teste[/]!')
    tracos()
if __name__ == '__main__':
    main()