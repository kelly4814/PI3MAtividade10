total = 0
maior = 0

for i in range(7):

    kg = float(input())

    total += kg

    if kg > maior:
        maior = kg

print(total)
print(maior)
