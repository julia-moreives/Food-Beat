restaurantes = [
    {"nome": "Casa da Pizza", "categoria": "Pizza", "ativo": False},
    {"nome": "Churrascaria do João", "categoria": "Churrasco", "ativo": True},
    {"nome": "Sushi Master", "categoria": "Japonês", "ativo": False}
]

def cadastrar(nome_restaurante, categoria):
    dados_restaurante = {
        "nome": nome_restaurante,
        "categoria": categoria,
        "ativo": False
    }

    restaurantes.append(dados_restaurante)

def alterar_status(nome_restaurante):
    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante["ativo"] = not restaurante["ativo"]
            return restaurante

    return None