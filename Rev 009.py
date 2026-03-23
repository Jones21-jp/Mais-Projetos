#Crie um programa para jogar JOKEMPO, usando a função random.randint

#Entrada de dados

import random

pc = random.randint(1, 3)
j = int(input('Escolha: '
              '\n1. Pedra'
              '\n2. Papel'
              '\n3. Tesoura -------> '))
print(f'Adversário = {pc}')

#Retorno dos dados

if j == pc:
    print('Empate')
elif (pc == 1 and j == 2) or (pc == 2 and j == 3) or (pc == 3 and j == 1):
    print('Você ganhou!!!')
else:
    print('Você perdeu!!!')