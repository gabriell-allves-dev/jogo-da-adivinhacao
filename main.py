import random
import time
import sys

green = '\033[1;32m'
red = '\033[1;31m'
print(f'{green}')

def caixa():
    print('='*45)

def jogo():
    caixa()
    print('='*6 + 'JOGO DA ADIVINHAÇÃO' + '='*6)
    caixa()

    print()

    caixa()
    num = random.randint(1,100)
    print('Estou pensando em um número entre 1 e 100...')
    time.sleep(0.5)
    print('\nSerá que você consegue descobrir?')
    time.sleep(1)
    caixa()

    while True:
        print()
        caixa()
        palpite = int(input('Digite seu palpite: '))
        caixa()
        print()
        time.sleep(0.5)

        if palpite < num:
            caixa()
            print('Quase lá')
            time.sleep(0.5)
            print(f'\n{red}Tente um número maior{green}')
            caixa()
            time.sleep(0.5)

        elif palpite > num:
            caixa()
            print('Quase lá')
            time.sleep(0.5)
            print(f'\n{red}Tente um número menor{green}')
            caixa()
            time.sleep(0.5)

        else:
            caixa()
            print(f'Número escolhido: {num}')
            time.sleep(0.5)
            print(f'\nPalpite escolhido: {palpite}')
            time.sleep(0.5)
            print('\nPARABÉNS VOCÊ ACERTOU!')
            caixa()
            time.sleep(1.5)
            print()
            break

def menu_interativo():
    caixa()
    time.sleep(0.5)
    print('[1] - Jogar novamente')
    time.sleep(0.5)
    print('[2] - Sair')
    time.sleep(0.5)
    caixa()
    time.sleep(0.5)
    print()

    caixa()
    time.sleep(0.5)
    opcao = int(input('Alternativa: '))
    time.sleep(0.5)
    caixa()
    print()
    return opcao

jogo()
while True:
    opcao = menu_interativo()

    if opcao == 1:
        jogo()

    elif opcao == 2:
        caixa()
        print('FINALIZANDO...')
        time.sleep(1)
        print('\nAguarde um pouco...')
        time.sleep(1.5)
        print(f'\n{red}FINALIZADO!{green}')
        caixa()
        time.sleep(0.5)
        sys.exit()

    else:
        print(f'{red}Valor inválido!{green}')