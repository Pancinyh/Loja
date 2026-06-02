def confirmacao(msg):
    while True:
        res = str(input(f'\033[97m{msg}\033[m \033[33m[S/N]\033[m').strip().upper())
        if res == 'S' or res == 'N':
            if res == 'N':
                return False
            else:
                return True
        else:
            print('\033[31mDigite apenas "S" ou "N".\033[m')