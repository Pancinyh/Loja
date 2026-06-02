from Defs.interface import *
from Defs.formatacao import *
from Defs.confirmacao import *
from time import sleep
from models import *
from database import *
from loja import *
from os import system

loja = Loja()
loja.clientes = carregar_clientes()
loja.produtos = carregar_produtos()
loja.pedidos = carregar_pedidos(loja)

while True:
    opcao = menu(['Se Cadastrar', 'Logar', 'Sair'])
    if opcao == 1:
        nome = leiaStr('Nome: '.strip().capitalize())
        while True:
            cpf = str(input('CPF: ').replace('.', '').replace('-', ''))
            try:
                validarCpf(cpf)
            except ValueError as e:
                print(f'\033[31mErro: \033[37m{e}\033[m')
                sleep(1.5)
            else:
                break
        try:
            cliente = loja.cadastrar_cliente(nome, cpf)
        except ValueError as e:
            print(f'\033[31mErro: \033[37m{e}\033[m')
            sleep(1.5)
        else:
            salvar_clientes(loja.clientes)
            print('\033[32mCliente cadastrado!\033[m')
            sleep(1.5)
            break
        sleep(1.5)
    elif opcao == 2:
        nome = leiaStr('Nome: '.strip().capitalize())
        while True:
            cpf = str(input('CPF: ').replace('.', '').replace('-', ''))
            try:
               validarCpf(cpf)
            except ValueError as e:
                print(f'\033[31mErro: \033[37m{e}\033[m')
                sleep(1.5)
            else:
                break
        if cpf in loja.clientes.keys():
            cliente = loja.clientes[cpf]
            if cliente.nome == nome:
                print('\033[32mLogado com sucesso.\033[m')
                sleep(1.5)
                break
            else:
                print('\033[31mNome ou CPF incorretos!\033[m')
        else:
            print('\033[31mNome ou CPF incorretos!\033[m')
        sleep(1.5)
    elif opcao == 3:
        title('FINALIZANDO PROGRAMA...', cor='vermelho')
        sleep(1.5)
        exit()
system('cls')

arq = f'identificacao_{cpf}.json'
carrinho = carregar_carrinho(arq, loja)

if carrinho == None:
    carrinho = Carrinho({}, cliente)

while True:
    print(f'Logado como \033[34m<{nome}>\033[m\n')
    opcao = menu(['Ver produtos disponíveis', 'Adicionar ao carrinho', 'Fazer pedido', 'Limpar carrinho', 'Histórico de Pedidos', 'ADMINISTRADOR', 'Sair'])
    if opcao == 1:
        if len(loja.produtos.keys()) > 0:
            title('PRODUTOS', 30)
            for _id, produto in loja.produtos.items():
                print(f'\033[97mID:\033[m {_id} - \033[34m{produto.nome if produto.nome != "" else "<desconhecido>"} | {formatacao(produto.preco)}\033[m')
            input('\033[33mPressione <ENTER> para sair.\033[m')
        else:
            print('\033[37mNão temos produtos cadastrados no momento.\033[m')
    elif opcao == 2:
        title('PRODUTOS', 30)
        for _id, produto in loja.produtos.items():
            print(f'ID: {_id} - {produto.nome if produto.nome != "" else "<desconhecido>"} | {formatacao(produto.preco)}')
        linha()
        while True:
            id = leiaNum('ID do produto que deseja adicionar: ')
            if id in loja.produtos.keys():
                quantidade = leiaNum('Quantidade: ')
                if 0 < quantidade <= loja.produtos[id].quantidade:
                    if id in carrinho.produtos.keys():
                        carrinho.produtos[id]['quantidade'] += quantidade
                    else:
                        carrinho.produtos[id] = {
                            'quantidade': quantidade,
                            'id': id
                        }
                    loja.produtos[id].quantidade -= quantidade
                    salvar_carrinho(carrinho.produtos, carrinho.cliente, arq)
                    salvar_produtos(loja.produtos)
                    print('\033[32mProduto adicionado.\033[m')
                    sleep(1.5)
                elif quantidade <= 0:
                    print('\033[31mErro: Digite um valor maior que 0.\033[m')
                elif quantidade > loja.produtos[id].quantidade:
                    print('\033[31mNão temos essa quantidade deste produto em estoque.\033[m')
            else:
                print('\033[31mDigite o ID corretamente.\033[m')
            sair = False
            while True:
                cont = str(input('Deseja continuar? [S/N]').strip().upper())
                if cont == 'N' or cont == 'S':
                    if cont == 'N':
                        print('\033[32mCarrinho atualizado!\033[m')
                        sleep(1.5)
                        sair = True
                        break
                    if cont == 'S':
                        break
                else:
                    print('\033[31mDigite apenas "S" ou "N".\033[m' )
            if sair:
                break
    elif opcao == 3:
        if len(carrinho.produtos.keys()) > 0:
            title('CARRINHO', 40, 'vermelho')
            for id, quantidade in carrinho.produtos.items():
                print(f'{'\033[33m•':>5} {loja.produtos[id].nome} \033[m\033[97m|\033[m \033[32m{formatacao(loja.produtos[id].preco)} \033[97m|\033[m Quantidade: {quantidade['quantidade']}\033[m')
            print(f'\033[1;97mVALOR TOTAL DO CARRINHO DE \033[32m{formatacao(carrinho.valor_total(loja))}\033[m')
            linha(40)
            conf = confirmacao('Deseja realizar o pedido?')
            if conf:
                try:
                    pedido = Pedido(cliente, carrinho.produtos)
                except ValueError as e:
                    print(f'\033[31mErro: {e}\033[m')
                else:
                    carrinho.produtos = {}
                    salvar_produtos(loja.produtos)
                    salvar_clientes(loja.clientes)
                    salvar_pedido(pedido)
                    carrinho.produtos = {}
                    print('\033[32mPedido concluido! Obrigado por comprar em nossa loja!\033[m')
        else:
            print('\033[31mNão existem produtos no carrinho no momento.\033[m')
            sleep(1.5)
    elif opcao == 4:
        conf = confirmacao('Tem certeza que deseja limpar o carrinho?')
        if conf:
            if len(carrinho.produtos.keys()) > 0:
                try:
                    carrinho.limpar_produtos(loja)
                except ValueError as e:
                    print(f'\033[31mErro: {e}\033[m')
                else:
                    salvar_produtos(loja.produtos)
                    salvar_carrinho(carrinho.produtos, carrinho.cliente, arq)
                    print('\033[32mCarrinho limpo.\033[m')
            else:
                print('\033[31mNão existem produtos adicionados em seu carrinho no momento.\033[m')
    elif opcao == 5:
        try:
            loja.ver_pedidos(cliente)
        except ValueError as e:
            print(f'\033[31mErro: {e}\033[m')
        else:
            input('\033[97mPressione \033[33m<ENTER> \033[97mpara sair.\033[m')
    elif opcao == 6:
        senha = 14102009
        res = leiaNum('Senha: ')
        if res == senha:
            while True:
                opcao = menu(['Adicionar produto', 'Remover produto', 'Sair'])
                if opcao == 1:
                    nome = str(input('Nome: '))
                    id = leiaNum('ID: ')
                    if id not in loja.produtos.keys():
                        preco = leiaNum('Preco: ', float)
                        quantidade = leiaNum('Quantidade em estoque: ')
                        loja.add_produto(nome, id, preco, quantidade)
                        salvar_produtos(loja.produtos)
                        print('\033[32mProduto adicionado!\033[m')
                    else:
                        print('\033[31mProduto já existente.\033[m')
                if opcao == 2:
                    print('PRODUTOS'.center(30))
                    for id, produto in loja.produtos.items():
                        print(f'\033[97mID:\033[m {id} - {produto.nome}')
                    id = leiaNum('ID do produto: ')
                    if id in loja.produtos.keys():
                        loja.produtos.pop(id)
                        salvar_produtos(loja.produtos)
                        salvar_carrinho(carrinho.produtos, carrinho.cliente, arq)
                        print('\033[32mProduto removido.\033[m')
                    else:
                        print('\033[31mDigite o ID corretamente.\033[m')
                if opcao == 3:
                    break
        else:
            print('\033[31mSenha incorreta.\033[m')
    elif opcao == 7:
        title('FINALIZANDO PROGRAMA...', cor='vermelho')
        sleep(1.5)
        break
    system('cls')
