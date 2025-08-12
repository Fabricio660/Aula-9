"""
Faça um Programa que leia um vetor de 10 números reais e mostre-os na ordem inversa."""

#Lendo 10 números
numeros = []
for i in range(5):
    num = float(input(f'Digite o {i+1}º número: '))
    numeros.append(num)

    #mostrando na ordem inversa
    print('/nNúmeros na ordem inversa.')
    for num in reversed(numeros):
        print(num)       


# numeros2 = [float(input(f'Digite o {i+1}º número:')) for i in range(5)]

# print('n/nNúmeros na ordem inversa:')
# print(*numeros2[::-1],sep='/n')