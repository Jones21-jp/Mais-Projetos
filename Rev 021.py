#Crie um programa que tenha a função volume(),
#que receba as dimensões de um cubo e mostre o volume do cubo

#Entrada de dados

def Volume(a):
    V = a**3
    return V

#Retorno dos dados
try:
    n = int(input('N: '))
    volume_do_cubo = Volume(n)
    print(f'O volume é {volume_do_cubo}cm')
except ValueError:
    print('Valor não suportado')