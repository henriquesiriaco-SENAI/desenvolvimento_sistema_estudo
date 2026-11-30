from dataclasses import dataclass
import os
os.system("cls")

#ONDE OS DADOS SERÃO SALVOS.
ARQUIVO = "gestao_clientes.csv"

#classe para definir os dados de um cliente
@dataclass
class Cliente:
    nome:str
    email:str
    telefone:str

# função para salvar os dados dos cliente.
def salvar_cliente():
    try:
        cadastrar = Cliente(
        nome=input('Digite seu nome: '),
        email=input('Digite seu e-mail: '),
        telefone=input('Digite seu telefone: ')
    )
        with open(ARQUIVO, 'a') as arquivo_clientes:
            arquivo_clientes.write(f'{cadastrar.nome}, {cadastrar.email}, {cadastrar.telefone}\n')
        print('Cliente cadastrado com sucesso!')
    except ValueError:
        print('Algum dado informado não está correto, tente novamente!')


#função para acessar os dados de todos os clientes no gestão_clientes.csv
def mostrar_todos_clientes():
    try:
        print("\n == CADASTRA CLIENTE ==")
        lista_clientes = []
        with open(ARQUIVO, 'r') as arquivo_clientes:
            for linha in arquivo_clientes:
                nome, email, telefone = linha.strip().split(',')
                lista_clientes.append(Cliente(nome,email,telefone))
        for cliente in lista_clientes:
            print(f"nome: {cliente.nome}")
            print(f"nome: {cliente.email}")
            print(f"nome: {cliente.telefone}")
            print("="*30)
    except FileNotFoundError:
        print("Arquivo não encontrado")

#menu do programa
while True:
    print('''
=== GESTÃO DE CLIENTES ===
1   -   CADASTRAR CLIENTES
2   -   EXIBIR TODOS OS CLIENTES
3   -   SAIR
''')
    try:
        opcao   =   int(input("Digite a opção desejada: "))
        print("\n")
        match opcao:
            case 1:
                salvar_cliente()
            case 2:
                mostrar_todos_clientes()
            case 3:
                exit()
            case _:
                print("\n Opção inválida, tente novamente!")
    except ValueError:
        print("Digite o número corretamente, tente novamente.... ")
    input("Pressione uma tecla para continuar...")
    os.system("cls")
