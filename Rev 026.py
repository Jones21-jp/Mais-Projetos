#Escreva um programa que crie uma lista com varios números lidos pelo usuário,
#em seguida, exiba apenas os números ímpares da lista.

#Entrada de dados
'''
l_números = []
impar = []
while True:
    n = (int(input('Número: ')))
    l_números.append(n)
    if n % 2 != 0:
        impar.append(n)
    print(l_números)
    print(impar)
    encerramento = input('Deseja continuar S/N: ').strip().upper()[0]
    if encerramento == 'N':
        print('Até Mais!!!')
        break
'''

def retorna_impar(y):
    return [x for x in y if x % 2 != 0]

numeros = []
while True:
    try:
        n = input('Digite um número[0000 para encerrar]:')
        if n == '0000':
            break
        numeros.append(int(n))
    except ValueError:
        print('Digite apenas números')

print(f'Lista ímpares = {retorna_impar(numeros)}')

#for i in numeros:
#if i % 2 != 0:
#print(i)