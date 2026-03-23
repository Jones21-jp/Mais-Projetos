#Escreva um programa que peça ao usuário para adivinhar um número entre 1 e 10
#E continue pedindo até que o usuário acerte o número.
#E no final, retorne também a quantidade de tentativas necessárias.

#Entrada de dados

import random
pc = random.randint(1, 10)
j = int(input('Número: '))
tentativas = 1

while j != pc:
    print(f'Você = {j} Adversário = {pc}'
        '\nVocê errou, tente novamente!')
    pc = random.randint(1, 10)
    j = int(input('Número: '))
    tentativas += 1
    #Retorno dos dados
    if j == pc:
        print(f'Você = {j} Adversário = {pc}'
              f'\nVocê acertou!!!'
              f'\nTentativas necessárias {tentativas}')
        break