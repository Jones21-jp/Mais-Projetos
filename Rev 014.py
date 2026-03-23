#Faça um programa que leia um número
#E retorne o fatorial !
#4! = 4 x 3 x 2 x 1

#Entrada de dados

n = int(input('Número: '))
fatorial = 1
contador = n

#Manipulação dos dados

while contador > 0:
    fatorial *= contador
    contador -= 1
print(f'O fatorial de {n} é {fatorial}')