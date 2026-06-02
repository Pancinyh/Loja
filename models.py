from datetime import date

class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

class Produto:
    def __init__(self, nome, id, preco, quantidade):
        self.nome = nome
        self.id = id
        self.preco = preco
        self.quantidade = quantidade

class Carrinho:
    def __init__(self, produtos, cliente):
        self.produtos = produtos
        self.cliente = cliente

    def valor_total(self, loja):
        total = 0
        for id, quantidade in self.produtos.items():
            total += (loja.produtos[id].preco * quantidade['quantidade'])
        return total

    def limpar_produtos(self, loja):
        ids = list()
        for id, produto in self.produtos.items():
            loja.produtos[id].quantidade += produto['quantidade']
            ids.append(id)
        for id in ids:
            self.produtos.pop(id)

class Pedido:
    def __init__(self, cliente, itens, data=date.today()):
        data_formatada = data.strftime('%d/%m/%Y')
        self.cliente = cliente
        self.itens = itens
        self.data = data_formatada

    def total(self, produtos, loja):
        tot = 0
        for id, quantidade in produtos.items():
            tot += (loja.produtos[id].preco * quantidade['quantidade'])
        return tot

    def to_dict(self):
        dados = {}
        dados = {
            'cliente': self.cliente.cpf,
            'itens': self.itens,
            'data': self.data
        }
        return dados