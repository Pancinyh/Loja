from time import sleep

cores = {
        'vermelho': '\033[31m',
        'verde': '\033[32m',
        'amarelo': '\033[33m',
        'azul': '\033[34m',
        'branco': '\033[97m',
        'vazio': '\033[m'
    }

def leiaNum(msg, type=int):
    while True:
        try:
            opcao = type(input(msg))
        except (ValueError, TypeError):
            print('\033[31mErro: Digite um número\033[m')
            sleep(1.5)
        else:
            return opcao

def leiaStr(msg):
    while True:
        res = str(input(msg))
        if res.isnumeric() or éreal(res):
            print('\033[31mErro: \033[37mSeu nome não deve conter números.\033[m')
        elif temCaractereEspecial(res):
            print('\033[31mErro: \033[37mSeu nome não deve conter caracteres especiais.\033[m')
        else:
            return res

def éreal(msg):
    try:
        float(msg)
        return True
    except ValueError:
        return False

def temCaractereEspecial(msg):
    caracteres = ['[', '{', ']', '}', '!' , '@', '#', '$', '%', '&', '*']
    res = str(msg)
    if res in caracteres:
        return True
    else:
        return False

def menu(lista):
    c = 0
    for o in lista:
        c += 1
        print(f'\033[33m{c} -\033[m \033[34m{o}\033[m')
    while True:
        escolha = leiaNum('\033[97mSua opcão:\033[m ')
        if 1 <= escolha <= c:
            return escolha
        else:
            print(f'\033[31mO valor deve ser entre 1 e {c}.\033[m')

def title(msg, tam=30, cor='vazio'):
    print(f'{cores[cor]}-{cores['vazio']}' * (tam))
    print(f'{cores[cor]}{msg}{cores['vazio']}'.center(tam+6))
    print(f'{cores[cor]}-{cores['vazio']}' * (tam))

def linha(tam=30):
    print('-' * tam)

def validarCpf(cpf):
    cpf = cpf.replace('.','').replace('-','')
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        raise ValueError('CPF inválido')
    # Digito 1-------------------------------------------------------------
    somas = list()
    n = 10
    c = 1
    for numero in cpf:
        numero = int(numero)
        if c <= 9:
            somas.append(numero * n)
            n-=1
        c += 1
    res = (sum(somas) % 11)
    if res < 2:
        digito1 = 0
    else:
        digito1 = 11 - res

    # DIGITO 2----------------------------------------------------------------------------
    somas = list()
    n = 11
    c = 1
    for numero in cpf:
        numero = int(numero)
        if c <= 10 and n >= 2:
            somas.append(numero * n)
            n -= 1
        c += 1
    res = (sum(somas) % 11)
    if res < 2:
        digito2 = 0
    else:
        digito2 = 11 - res
    if cpf[-2] == str(digito1) and cpf[-1] == str(digito2):
        return
    elif cpf[-2] != str(digito1) or cpf[-1] != str(digito2) or len(cpf) != 11 or cpf == cpf[0] * 11:
        raise ValueError('CPF inválido.')
