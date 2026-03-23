'''
Faça um programa que ajude um jogador da MEGA SENA a criar palpites.
O programa vai perguntar quantos jogos serão gerados
e vai sortear 6 números entre 1 a 60 para cada jogo, cadastrando tudo em uma lista composta
'''
'''
import random

Palpites = []

for i in range(int(input('Quantos jogos serão gerados: '))):
    n1 = random.randint(1, 60)
    n2 = random.randint(1, 60)
    n3 = random.randint(1, 60)
    n4 = random.randint(1, 60)
    n5 = random.randint(1, 60)
    n6 = random.randint(1, 60)
    i = Palpites.append([n1,n2,n3,n4,n5,n6])
print('Os palpites são: ')
for i in Palpites:
    print(f'- {i}')
'''

import random

palpite = []
palpites = []

try:
    n = int(input('n: '))
except ValueError:
    print('Erro, ')

    for i in range(n):
        for i in range(6):
            aleatorio = random.randint(1, 60)
            while aleatorio in palpite:
                aleatorio = random.randint(1, 60)
            palpite.append(aleatorio)

        palpites.append(palpite[:])
        palpite.clear()

    for i in palpites:
        print(sorted(i))