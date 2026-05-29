soma = 0
acima = 0
vendas = []

for i in range(6):

    valor = float(input())

    vendas.append(valor)

    soma += valor

media = soma / 6

for i in vendas:

    if i > media:
        acima += 1

print(soma)
print(media)
print(acima)
