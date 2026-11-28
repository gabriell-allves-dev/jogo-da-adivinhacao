import random
import time

print('='*6 + 'JOGO DA ADIVINHAÇÃO' + '='*6)

num = random.randint(1,100)
print('Estou pensando em um número entre 1 e 100...')
time.sleep(0.5)
print('Será que você consegue descobrir?')
time.sleep(1)

while True:
    palpite = int(input('Digite seu palpite: '))
    time.sleep(0.5)

    if palpite < num:
        print('Quase lá')
        time.sleep(0.5)
        print('Tente um número maior')
        time.sleep(0.5)

    elif palpite > num:
        print('Quase lá')
        time.sleep(0.5)
        print('Tente um número menor')
        time.sleep(0.5)

    else:
        print(f'Número escolhido: {num}')
        time.sleep(0.5)
        print(f'Palpite escolhido: {palpite}')
        time.sleep(0.5)
        print('Parabéns você acertou!')
        time.sleep(0.5)
        break