import os

restaurantes = [{"nome": "Casa da Pizza", "categoria": "Pizza", "ativo": False},
                {"nome": "Churrascaria do João", "categoria": "Churrasco", "ativo": True},
                {"nome": "Sushi Master", "categoria": "Japonês", "ativo": False}]

def exibir_nome_programa():
    print("""
    ███████╗░█████╗░░█████╗░██████╗░██████╗░███████╗░█████╗░████████╗
    ██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔══██╗╚══██╔══╝
    █████╗░░██║░░██║██║░░██║██║░░██║██████╦╝█████╗░░███████║░░░██║░░░
    ██╔══╝░░██║░░██║██║░░██║██║░░██║██╔══██╗██╔══╝░░██╔══██║░░░██║░░░
    ██║░░░░░╚█████╔╝╚█████╔╝██████╔╝██████╦╝███████╗██║░░██║░░░██║░░░
    ╚═╝░░░░░░╚════╝░░╚════╝░╚═════╝░╚═════╝░╚══════╝╚═╝░░╚═╝░░░╚═╝░░░
    """)

def exibir_menu():
    print("1. Cadastrar restaurante")
    print("2. Listar restaurante")
    print("3. Alterar status do restaurante")
    print("4. Sair\n")

def finalizar_app():
    exibir_subtitulo("Finalizando o app")

def voltar_menu():
    input("\nDigite uma tecla para voltar ao menu principal ")
    main()

def opcao_invalida():
    print("Opção inválida, tente novamente\n")
    voltar_menu()

def exibir_subtitulo(texto):
    os.system("cls")
    linha = "-" * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_restaurante():
    """
    Essa função é responsável por cadastrar um novo restaurante
    Input:
    - Nome do restaurante
    - Categoria
    Output:
    - Adiciona um novo restaurante à lista de restaurantes
    """
    exibir_subtitulo("Cadastrar restaurante")
    nome_restaurante = input("Digite o nome do restaurante: ")
    categoria = input(f"Digite a categoria do restaurante {nome_restaurante}: ")
    dados_restaurante = {"nome": nome_restaurante, "categoria": categoria, "ativo": False}
    restaurantes.append(dados_restaurante)
    print(f"O restaurante {nome_restaurante} foi cadastrado com sucesso!")
    voltar_menu()

def listar_restaurantes():
    exibir_subtitulo("Listar restaurantes")

    print(f"{"Nome do Restaurante".ljust(22)} | {"Categoria".ljust(20)} | {"Status"}")

    for restaurante in restaurantes:
        nome_restaurante = restaurante["nome"]
        categoria = restaurante["categoria"]
        ativo = "Ativado" if restaurante["ativo"] else "Desativado"

        print(f"- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}")
    voltar_menu()

def alterar_status_restaurante():
    exibir_subtitulo("Alterar status do restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja alterar o status: ")

    restaurante_encontrado = False
    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrado = True
            restaurante["ativo"] = not restaurante["ativo"]
            mensagem_status = f"O restaurante {nome_restaurante} foi ativado com sucesso!" if restaurante["ativo"] else f"O restaurante {nome_restaurante} foi desativado com sucesso!"
            print(mensagem_status)
    if not restaurante_encontrado:
        print(f"O restaurante {nome_restaurante} não foi encontrado.")

    voltar_menu()

def escolher_opcao():
    try: 
        opcao_escolhida = int(input("Digite a opção desejada: "))

        match opcao_escolhida:
            case 1:
                cadastrar_restaurante()
            case 2:
                listar_restaurantes()
            case 3:
                alterar_status_restaurante()
            case 4:
                finalizar_app()
            case _:
                opcao_invalida()
    except:
        opcao_invalida()

def main():
    os.system("cls")
    exibir_nome_programa()
    exibir_menu()
    escolher_opcao()

if __name__ == "__main__":
    main()

# Vídeo: Melhorando a visualização - 4:53