# 🍽️ Food Beat

**Food Beat** é uma aplicação desenvolvida em **Python** para gerenciamento de restaurantes por meio de uma interface de linha de comando (CLI).

O projeto permite cadastrar restaurantes, visualizar os registros existentes e alterar o status de funcionamento (ativado/desativado). Além da aplicação das funcionalidades básicas, o projeto utiliza **modularização, separação entre interface e lógica de negócio e testes automatizados com Pytest**.

## 📌 Funcionalidades

- ✅ Cadastro de novos restaurantes
- 📋 Listagem de restaurantes cadastrados
- 🔄 Alteração do status de funcionamento
- 🖥️ Interface interativa via terminal (CLI)
- ⚠️ Tratamento de entradas inválidas
- 🧩 Separação entre interface e lógica de negócio
- 🧪 Testes automatizados com Pytest

## 🛠️ Tecnologias e conceitos utilizados

- **Python 3**
- Listas e dicionários
- Funções
- Estruturas condicionais
- `match-case`
- Laços de repetição
- Tratamento de exceções (`try/except`)
- Modularização de código
- Separação entre interface e lógica de negócio
- Testes automatizados com **Pytest**
- Git e GitHub

## 📂 Estrutura do projeto

```text
📦 Food-Beat
 ┣ 📂 testes
 ┃ ┗ 📜 test_restaurante.py
 ┣ 📜 main.py
 ┣ 📜 restaurante.py
 ┣ 📜 .gitignore
 ┗ 📜 README.md
```

### 🔎 Responsabilidade dos arquivos

- **`main.py`** → responsável pela interface do sistema, menus, entradas do usuário e mensagens exibidas no terminal.
- **`restaurante.py`** → concentra os dados e a lógica de negócio relacionada aos restaurantes, como cadastro e alteração de status.
- **`testes/test_restaurante.py`** → contém os testes automatizados das principais regras de negócio.
- **`.gitignore`** → impede que arquivos gerados automaticamente pelo Python e pelo Pytest sejam enviados ao repositório.

## ▶️ Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/julia-moreives/Food-Beat.git
```

### 2. Acesse a pasta do projeto

```bash
cd Food-Beat
```

### 3. Execute a aplicação

```bash
python main.py
```

## 🧪 Executando os testes

O projeto utiliza **Pytest** para validar automaticamente as principais regras de negócio.

### Instale o Pytest

```bash
python -m pip install pytest
```

### Execute os testes

```bash
python -m pytest
```

Para visualizar detalhadamente cada teste:

```bash
python -m pytest -v
```

Um resultado como o exemplo abaixo indica que os testes foram executados com sucesso:

```text
3 passed
```

## 🏗️ Organização e boas práticas

O projeto foi estruturado buscando separar responsabilidades:

**Interface → `main.py`**

Responsável pela interação com o usuário, incluindo `input()`, `print()`, menus e mensagens.

**Lógica de negócio → `restaurante.py`**

Responsável pelas operações relacionadas aos restaurantes, evitando misturar as regras do sistema com a interface.

**Testes → `testes/test_restaurante.py`**

Responsável por verificar automaticamente se as principais funções da aplicação continuam funcionando conforme esperado.

Essa organização facilita a manutenção do código, a identificação de erros e a implementação de novas funcionalidades.

## 📖 Conceitos praticados

Durante o desenvolvimento deste projeto foram praticados:

- Organização e modularização de código
- Separação de responsabilidades
- Manipulação de listas e dicionários
- Criação e reutilização de funções
- Estruturas condicionais e de repetição
- Tratamento de exceções
- Desenvolvimento de aplicações CLI
- Criação de testes automatizados
- Validação de regras de negócio
- Uso de Git e GitHub para versionamento

## 🚀 Próximos passos

Algumas possibilidades de evolução para o projeto:

- [ ] Persistência dos dados em banco de dados
- [ ] Implementação de busca e filtros
- [ ] Validação mais completa dos dados cadastrados
- [ ] Ampliação da cobertura de testes
- [ ] Criação de uma interface gráfica ou aplicação web
- [ ] Implementação de testes de integração

## Informações adicionais ☺️

Este projeto também representa meu processo de aprendizado e evolução na programação. Após receber uma sugestão de melhoria em uma publicação sobre o Food Beat, aproveitei a oportunidade para estudar e aplicar novos conceitos ao projeto.

A partir dessa indicação, implementei a **separação entre a interface e a lógica de negócio**, organizei melhor a estrutura dos arquivos e **adicionei testes automatizados com Pytest**.

Mais do que apenas fazer o projeto funcionar, o objetivo foi entender como torná-lo mais organizado, testável e próximo das boas práticas utilizadas no desenvolvimento de software.

E um agradecimento especial ao **William Bezerra da Silva** pela indicação e pelas sugestões técnicas que contribuiram para a evolução deste projeto.

**Cada melhoria aplicada representa uma nova etapa no meu aprendizado.** 🚀

## 👩‍💻 Desenvolvido por **Julia Moreira**

GitHub: https://github.com/julia-moreives