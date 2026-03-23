#Escreva um programa que imprima a tabuada de um número fornecido pelo usuário.

#Entrada de dados

n = int(input('Número: '))

#Retorno dos dados

for x in range(11):
    print(f'{n} X {x} = {n * x}')