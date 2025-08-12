"""
Faça um Programa que leia um vetor de 5 números inteiros e mostre-os."""

#Criar uma Lista
lista = []
#varrer a lista para cinco números
for i in range(5):
 #pedindo ao usuário para digitar o valor na lista   
    l = int(input(f'Digite o {i+1}º Número da lista '))

#gravando o número na lista
    lista.append(l)   

#imprimir o conteúdo da lista
for i in range(5):
    # print(lista)
    print(f'A posição ->{lista} na lista tem o conteúdo {lista[i]}')