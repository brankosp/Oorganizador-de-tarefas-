from colorama import Fore, Style, init
import time 
 
init(autoreset=true)

# Lista para armazenar tarefas 
tarefas = []

print("=== SISTEMA DE TAREFAS ===")
time.sleep(1)
print("Carregando seu organizador...")
time.sleep(1)

def mostrar_menu():
    print("\nMENU:")
    print("1 - Adicionar tarefa")
    print("2 - Marcar tarefa como concluida")
    print("3 - Remover tarefa ")
    print("4 - Lista tarefa")
    print("5 - Sair")
   
def adicionar_tarefa():
    nome = input("Digite o nome da tarefa: ").strip()
    if nome == "":
        print("Tarefa não pode ser vazia!")
        return
    tarefa = {"nome":nome,"status": "pendente"}
    tarefas.append(tarefa)
    print(f"tarefa '{nome}' adicionado com sucesso!")
    
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção:")
    
    if opcao == "1":
        # aqui vai a função de adicionar tarefa
        pass
    elif opcao == "2":
        # função para marcar como concluída
        pass
    elif opcao == "3":
        # função para remover tarefa
        pass
    elif opcao == "4":
        # função para listar tarefas
        pass
    
    elif opcao == "5":
        print("Saindo do organizador...")
        time.sleep(1)
        break
    
    else:
        print("Opção inválida. Tente novamente.")