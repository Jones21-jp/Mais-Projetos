#Crie um programa para jogar par ou ímpar com o usuário,
#e só pare quando perder. Ao final deve mostrar a quantidade de vitórias

#Entrada de dados

import random

pc = random.randint(1, 10)
vitorias = 0

#Retorno dos dados
while True:
    try:
        print('-----------------------------------------------')
        escolha = input('Par ou Ímpar [P/I]: ').strip().upper()[0]
        j = int(input('Digite um número de 1 a 10: '))
        while j < 1 or j > 10:
            j = int(input('Digite um número de 1 a 10: '))
        if ((pc + j)) % 2 == 0 and escolha == 'P' or ((pc + j)) % 2 != 0 and escolha == 'I':
            print(f'Adversário {pc}'
                  f'\n{pc + j}, Você ganhou!!!')
            vitorias += 1
        else:
            print(f'Adversário {pc}'
                  f'\n{pc + j}, Você perdeu!!!'
                  f' {vitorias} vitórias')
            break
    except ValueError:
        print('Erro: valor não suportado')
        continue