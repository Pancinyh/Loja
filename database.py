import json

import loja
from models import *

def salvar_clientes(clientes):
    dados = dict()

    for cpf, cliente in clientes.items():
        dados[cpf] = {
            'nome': cliente.nome,
            'cpf': cliente.cpf,
        }
    with open('clientes.json', 'w') as c:
        json.dump(dados, c)

def carregar_clientes():
    clientes = dict()
    try:
        with open('clientes.json', 'r') as c:
            dados = json.load(c)
            for cpf, infos in dados.items():
                cliente = Cliente(infos['nome'], cpf)
                clientes[cpf] = cliente
    except (FileNotFoundError, json.JSONDecodeError):
        print('\033[37mArquivo de clientes inválido. Criando novo.\033[m')
        with open('clientes.json', 'x') as c:
            json.dump({}, c)
        return {}
    return clientes

def salvar_produtos(produtos):
    dados = dict()

    for id, produto in produtos.items():
        dados[id] = {
            'nome': produto.nome,
            'id': produto.id,
            'preco': produto.preco,
            'quantidade': produto.quantidade
        }
    with open('produtos.json', 'w') as p:
        json.dump(dados, p)

def salvar_pedido(pedido):
    try:
        with open('pedidos.json', 'r') as f:
            dados = json.load(f)
    except:
        dados = {}
    cpf = str(pedido.cliente.cpf)
    if cpf not in dados.keys():
        dados[cpf] = []
    dados[cpf].append(pedido.to_dict())
    with open('pedidos.json', 'w') as f:
        json.dump(dados, f, indent=4)

def carregar_pedidos(loja):
    dados = {}
    try:
        with open('pedidos.json', 'r') as f:
            dados = json.load(f)
    except FileNotFoundError:
        with open('pedidos.json', 'x') as f:
            json.dump({}, f)
            return dados
    pedidos = {}
    for cpf, lista in dados.items():
        cliente = loja.clientes.get(cpf)

        if cliente is None:
            continue

        pedidos_cliente = []

        for p in lista:
            pedido = Pedido(
                cliente= cliente,
                itens=p['itens'],
            )
            pedido.data = p['data']
            pedidos_cliente.append(pedido)
        pedidos[cpf] = pedidos_cliente
    return pedidos

def carregar_produtos():
    produtos = dict()

    try:
        with open('produtos.json', 'r') as p:
            dados = json.load(p)
            for id, infos in dados.items():
                id = int(id)
                produto = Produto(infos['nome'], id, infos['preco'], infos['quantidade'])
                produtos[id] = produto
    except FileNotFoundError:
        with open('produtos.json', 'x') as p:
            json.dump({}, p)
        print('Arquivo não existe.')
    except json.JSONDecodeError:
        print('\033[31mERRO: Arquivo produtos.json corrompido.\033[m')
        exit()
    return produtos

def salvar_carrinho(produtos, cliente, arq):
    dados = dict()

    for id_prod, produto in produtos.items():
        dados[id_prod] = {
            'quantidade': produto['quantidade'],
        }
        dados['cliente'] = {
            'nome': cliente.nome,
            'cpf': int(cliente.cpf)
    }
    with open(arq, 'w') as carrinho:
        json.dump(dados, carrinho)

def carregar_carrinho(arq, loja):
    produtos = dict()
    cliente = None

    try:
        with open(arq, 'r') as carrinho:
            dados = json.load(carrinho)
        if not dados:
            return None
        for id, infos in dados.items():
            if id == 'cliente':
                continue
            id = int(id)
            if id not in loja.produtos.keys():
                continue
            else:
                produto = loja.produtos[id]
                produtos[id] = {
                    'quantidade': infos['quantidade']
                }
        cliente = Cliente(dados['cliente']['nome'], int(dados['cliente']['cpf']))
        return Carrinho(produtos, cliente)
    except FileNotFoundError:
        with open(arq, 'x') as carrinho:
            json.dump({}, carrinho)
        return None
    except json.JSONDecodeError:
        print('\033[37mCarrinho corrompido. Criando novo...\033[m')
        return None
