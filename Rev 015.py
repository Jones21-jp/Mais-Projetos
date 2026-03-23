#Escreva um programa que leia um número n inteiro qualquer
#e mostra na tela os n primeiros elementos de uma Sequência de Fibonacci

#Entrada de dados

n = int(input('Número: '))
a, b = 0, 1
contador = 0

#Retorno dos dados

while contador < n:
    print(a, end=' ')
    p = a + b
    a = b
    b = p
    contador += 1