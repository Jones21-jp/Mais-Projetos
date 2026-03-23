#Escreva um programa que peça ao usuário um número
#e imprima se é par ou ímpar

#Entrada de dados

n = int(input('Número: '))

#Retorno dos dados

if n % 2 == 0:
    print(f'{n} é Par')
else:
    print(f'{n} é Ímpar')