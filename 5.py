"""
Faça um Programa que leia 20 números inteiros e armazene-os num vetor. 
Armazene os números pares no vetor PAR e os números IMPARES no vetor impar. 
Imprima os três vetores"""

numeros = []
pares = []
impares = []
for i in range(10):
    num = int(input(f'Digite o {i+1}º numero: '))
    numeros.append(num)


    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print('Vetor completo',numeros)
print('Vetor de pares',pares)
print('Vetor de impares',impares)