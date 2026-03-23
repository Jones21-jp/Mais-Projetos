#Escreva um programa que peça ao usuário uma letra
#e imprima se é uma vogal ou consoante.

#Entrada dos dados

letra = input('Letra:').strip().lower()

#Retorno dos dados

if letra in 'aáàâãeéèêiíìîoóòôõuúùû':
    print(f'{letra} é Vogal')
else:
    print(f'{letra} é Consoante')