#Crie um programa que pede ao usuário para digitar dois números e, em seguida, divide o primeiro número pelo segundo número.
#No entanto, o programa deve ser capaz de lidar com a possibilidade de o usuário digitar um valor inválido, como uma string ou o número zero.

#Entrada e retorno dos dados

while True:
    try:
        n1 = float(input('Número: '))
        n2 = float(input('Número: '))
        print(f'= {n1 / n2}')
    except ZeroDivisionError:
        print('Erro: divisão por zero')
    except ValueError:
        print('Erro: valor inserido não suportado')
        continue