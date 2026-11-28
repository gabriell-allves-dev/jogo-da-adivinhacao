import random
import time

def caixa():
    print('='*45)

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
        print('\nTente um número maior')
        caixa()
        time.sleep(0.5)

    elif palpite > num:
        caixa()
        print('Quase lá')
        time.sleep(0.5)
        print('\nTente um número menor')
        caixa()
        time.sleep(0.5)

    else:
        caixa()
        print(f'Número escolhido: {num}')
        time.sleep(0.5)
        print(f'\nPalpite escolhido: {palpite}')
        time.sleep(0.5)
        print('\nParabéns você acertou!')
        caixa()
        time.sleep(0.5)
        break