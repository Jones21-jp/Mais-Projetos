#Escreva um programa que leia o raio de uma esfera, e calcule o seu volume e área.

#V = (4/3) . π . r³
#A = 4 . π . r²

#Saída esperada:

#Volume da Esfera: Y
#Área da esfera: X

#Entrada de dados

r = float(input('Digite o raio: '))

#Manipulação dos dados

V = (4/3) * 3.1415 * r
A = 4 * 3.1415 * r

#Retorno dos dados

print(f'Volume da esfera = {V}\n'
      f'Área da esfera = {A}')

