import json
import os
import uuid
from datetime import datetime

arquivo_produtos = "dados_produtos.json"
arquivo_vendas = "dados_vendas.json"


aco_inoxidavel = 7.95
aco_carbono = 7.85
aco_galvanizado = 7.14

def calcular_peso(dados):
  produtos = dados.copy()

  for produto in produtos:
    if produto["tipo"] == "cantoneira":
      calculo = ((produto["medida"]["espessura"] * produto["medida"]["aba 1"] + produto["medida"]["aba 2"]) * produto["medida"]["espessura"] * 0.00785) * produto["medida"]["comprimento"]

      return calculo

    if produto["tipo"] == "metalon":
      calculo = (2 * (produto["medida"]["altura"] + produto["medida"]["largura"]) - 4 * produto["medida"]["espessura"]) * produto["medida"]["espessura"] * 0.00785

      return calculo

    if produto["tipo"] == "cano":
      calculo = ((produto["medida"]["diametro"] - produto["medida"]["espessura"]) * produto["medida"]["espessura"] * 0.02466)


def carregar_dados_produtos():
    if os.path.exists(arquivo_produtos):
        with open(arquivo_produtos, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def carregar_dados_vendas():
    if os.path.exists(arquivo_vendas):
      with open(arquivo_vendas, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []
    return []


def gerar_id():
  return str(uuid.uuid4())[:8]


def salvar_dados_produtos(dados):
    with open(arquivo_produtos, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

def salvar_dados_vendas(dados):
  with open(arquivo_vendas, "w", encoding="utf-8") as f:
    json.dump(dados, f, indent=4, ensure_ascii=False)

def adicionar(dados):
    agora = datetime.now()

    registro = agora.strftime("%A, %d/%m/%Y %H:%M:%S")

    produto = {
        "codigo": gerar_id(),
        "tipo": input("Tipo do produto: "),
        "forma": input("Forma do produto (circular, quadrada, retangular): "),
        "medida": {
            "espessura": float(input("Espessura (mm): ")),
            "altura": float(input("Altura (mm): ")),
            "largura": float(input("Largura do produto (mm): ")),
            "comprimento": float(input("Comprimento do produto (mm)")),
        },
        "peso": float(input("Peso (kg): ")),
        "preco": float(input("Preço (R$): ")),
        "estado": input("Estado do produto: "),
        "data": registro
    }
    if produto["tipo"] == "cantoneira":
      aba1 = input("Informe a aba 1: ")
      aba2 = input("Informe a aba 2: ")
      espessura = input("Informe a espessura: ")
      estado = input("Informe o estado: ")
      comprimento = input("Informe o comprimento: ")
      data = registro
      preco = input("Informe o preco: ")
      return produto == {
          "codigo": gerar_id(),
          "tipo": "cantoneira",
          "medida": {
              "espessura": espessura,
              "aba 1": aba1,
              "aba 2": aba2,
              "comprimento": comprimento,
              "data": data
          },
          "peso": calcular_peso(),
          "preco": preco,
          "estado": estado,
          "data": data
      }
    if produto["tipo"] == "metalon":
      A = input("Informe o tamanho da altura: ")
      B = input("Informe a base: ")
      espessura = input("Informe a espessura: ")
      data = registro

    if produto["forma"] == "circular":
      produto["medida"]["diametro"] = float(input("Informe o diametro: "))

    dados.append(produto)
    salvar_dados(dados)

    print("\nProduto cadastrado com sucesso!")
    print(produto)

def venda(dados_vendas):
  produtos = dados.copy()
  agora = datetime.now()
  registro = agora.strftime("%A, %d/%m/%Y %H:%M:%S")

  for produto in produtos:
    print(produto)

  venda = {
        "codigo": gerar_id(),
        "codigo_produto": input("Código do produto"),
        "descricao": input("Descricao da venda: "),
        "quantidade": input("Quantidade (unidades)"),
        "peso": float(input("Peso (kg): ")),
        "preco": float(input("Preço (R$): ")),
        "estado": input("Estado do produto: "),
        "cliente": input("Nome do cliente: "),
        "pagamento": input("Inserir a forma de pagamento: "),
        "data": registro
    }

  if venda["codigo_produto"] not in dados:
    print("Nao foi possivel cadastrar! código do produto inexistente")
  else:
    dados.append(venda)

    salvar_dados(dados)

    print("Venda gerada")
    print(venda)


def excluir(dados):
  produtos = dados.copy()

  print(produtos)

  codigo = input("Digite o ID do produto:")

  for produto in produtos:

    if produto["codigo"] == codigo:

      print(produto)

      dados.remove(produto)
      salvar_dados(produtos)
      print("produto excluído com sucesso!")
      return

  print("produto não encontrado...")

def alterar_produto(dados):
  produtos = dados.copy()

  print("Produtos:")
  print(produtos)

  codigo = input("Informe o código do produto que deseja alterar: ")

  for produto in produtos:
    if produto["codigo"] == codigo:
      campo = str(input("Informe o campo que deseja alterar: "))
      if campo == "medida":
        info = input("espessura, altura, largura, comprimento ou diametro? ")
        if info == "espessura":
          produto["medida"]["espessura"] = input("Digite a nova espessura: ")
        if info == "altura":
          produto["medida"]["altura"] = input("Digite a nova altura: ")
        if info == "largura":
          produto["medida"]["largura"] = input("Digite a nova largura: ")
        if info == "comprimento":
          produto["medida"]["comprimento"] = input("Digite o novo comprimento: ")
        if info == "diametro":
          produto["medida"]["diametro"] = input("Digite o novo diametro: ")
      else:
        produto[f"{campo}"]= input("Digite o novo valor do campo: ")

def listar(dados_produtos, dados_vendas):
    if not dados_produtos:
        print("Nenhum produto cadastrado.")
        return

    for produto in dados_produtos:
        print(
            f"\nCódigo: {produto['codigo']} |"
            f"\nTipo: {produto['tipo']} | "
            f"\nMedida: {produto['medida']} mm | "
            f"\nPeso: {produto['peso']} kg | "
            f"\nPreço: R$ {produto['preco']:.2f} | "
            f"\nEstado: {produto['estado']} |"
            f"\nData: {produto['data']}"
        )

def ordenar_espessura(dados):
  produtos = dados.copy()

  for i in range(len(produtos)):
    for j in range(0, len(produtos) -i -1):
      if produtos[j]["espessura"] > produtos[j + 1]["espessura"]:
        produtos[j], produtos[j + 1] = (produtos[j + 1], produtos[j])

  for produto in produtos:
    print(f"código:",produto["codigo"],"|","Produto Especificacao:",produto["Especificacao"],"|","espessura:",produto["espessura"],"mm")


def calculo_chapas(dados):
  produtos = dados.copy()

  espessura = [1, 7/8, 3/4, 5/8, 1/2, 3/8, 1/4, 1/8]

  for produto in produtos["tipo"]:
    if produto["tipo"] == 'chapa':
      print(produto["medida"]["espessura"])



dados_produtos = carregar_dados_produtos()
dados_vendas = carregar_dados_vendas()

while True:
    print("\n--- CONTROLE DE PRODUTOS ---")
    print("1 - Adicionar produto")
    print("2 - Listar produtos")
    print("3 - Adicionar venda")
    print("4 - Ordenar Produtos p/ Espessura")
    print("5 - Excluir produto da lista p/ código")
    print("6 - Alterar informacoes do produto")
    print("7 - Abrir o menu de usuário")
    print("8 - Calcular preço por medidas")
    print("9 - Abrir definicoes de conta")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar(dados_produtos)
    elif opcao == "2":
        listar(dados_produtos, dados_vendas)
    elif opcao == "3":
        venda(dados_vendas)
    elif opcao == "4":
        ordenar_espessura(dados_produtos)
    elif opcao == "5":
        excluir(dados_produtos)
    elif opcao == "6":
      alterar_produto(dados_produtos)
    elif opcao == "7":
      menu_usuario()
    elif opcao == "9":
      definicao_conta()
    elif opcao == "0":
        break
    else:
        print("Opção inválida.")