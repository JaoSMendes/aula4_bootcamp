estoque = {"Teclado": 10, "Mouse": 0, "Monitor": 3, "CPU": 0}
produtos = 0
for c in range(len(estoque)):
    if estoque.values(c) > 0:
        produtos += 1
print(produtos)