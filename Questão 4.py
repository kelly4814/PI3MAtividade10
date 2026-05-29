maior = -999999
menor = 999999
soma = 0

for i in range(5):

    n = int(input())

    if n > maior:
        maior = n

    if n < menor:
        menor = n

    soma += n

print(maior)
print(menor)
print(soma / 5)
