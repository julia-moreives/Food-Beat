from restaurante import cadastrar, alterar_status, restaurantes


def test_cadastrar_restaurante():
    quantidade_anterior = len(restaurantes)

    cadastrar("Teste Restaurante", "Teste")

    assert len(restaurantes) == quantidade_anterior + 1


def test_alterar_status():
    cadastrar("Restaurante Teste Status", "Teste")

    restaurante = alterar_status("Restaurante Teste Status")

    assert restaurante is not None
    assert restaurante["ativo"] is True


def test_restaurante_nao_encontrado():
    restaurante = alterar_status("Restaurante Inexistente")

    assert restaurante is None