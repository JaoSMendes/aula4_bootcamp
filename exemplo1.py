s = input('Digite uma frase')
contagem = {}

for c in s:
    if c in contagem:
        contagem[c] += 1
    else:
        contagem[c] = 1

print(contagem)