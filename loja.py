import loja
from models import *
from Defs.interface import linha, title
from Defs.formatacao import formatacao

class Loja:
    def __init__(self):
        self.produtos = {}
        self.clientes = {}
        self.pedidos = {}

    def add_produto(self, nome, id, preco, quantidade):
        produto = Produto(nome, id, preco, quantidade)
        self.produtos[id] = produto

    def cadastrar_cliente(self, nome, cpf):
        c = cpf.replace('.', '').replace('-','')
        if cpf not in self.clientes.keys():
            cliente = Cliente(nome, cpf)
            self.clientes[cpf] = cliente
            return cliente
        else:
            raise ValueError('\033[31mCPF já cadastrado.\033[m')

    def ver_pedidos(self, cliente):
        if len(self.pedidos.keys()) > 0:
            pedido = self.pedidos.get(str(cliente.cpf))
            if not pedido:
                raise ValueError('Nenhum pedido encontrado.')

            n = 1
            title('HISTÓRICO DE PEDIDOS', 40, 'azul')
            for item in pedido:
                print(f'\033[97mPedido N-{n} - \033[37m{item.data}\033[m')
                total = 0
                for id, infos in item.itens.items():
                    id = int(id)
                    print(f'\033[35m• Produto: \033[97m{self.produtos[id].nome} | \033[35mQuantidade: \033[97m{infos['quantidade']}\033[m')
                    total += (self.produtos[id].preco * infos['quantidade'])
                print(f'\033[97mValor total: \033[32m{formatacao(total)}\033[m')
                linha(40)
                n += 1
        else:
            raise ValueError('Nenhum pedido encontrado.')
