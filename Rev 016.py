#Crie uma calculadora que após ler 3 valores, mostre e opere de acordo com as opções:

#1.	Somar
#2.	Multiplicar
#3.	Maior
#4.	Novos números
#5.	Sair do programa

#Entrada de dados

n1 = int(input('Digite o primeiro valor: '))
n2 = int(input('Digite o segundo valor: '))
n3 = int(input('Digite o terceiro valor: '))

#Retorno dos dados

while True:
    try:
        n = int(input('Digite a sua escolha'
                  '\n1. Somar'
                  '\n2. Multiplicar'
                  '\n3. Maior'
                  '\n4. Novos números'
                  '\n5. Sair do programa -------> '))
    if n == 1:
        print(f'= {n1 + n2 + n3}')
    elif n == 2:
        print(f'= {n1 * n2 * n3}')
    elif n == 3:
        if n1 > n2 and n1 > n3:
            print(f'{n1} é o maior')
        elif n2 > n1 and n2 > n3:
            print(f'{n2} é o maior')
        else:
            print(f'{n3} é o maior')
    elif n == 4:
        n1 = int(input('Digite o primeiro valor: '))
        n2 = int(input('Digite o segundo valor: '))
        n3 = int(input('Digite o terceiro valor: '))
    elif n == 5:
        print('Até logo!!!')
        break
while n < 1 or n > 5:
    n = int(input('Digite a sua escolha'
                  '\n1. Somar'
                  '\n2. Multiplicar'
                  '\n3. Maior'
                  '\n4. Novos números'
                  '\n5. Sair do programa -------> '))