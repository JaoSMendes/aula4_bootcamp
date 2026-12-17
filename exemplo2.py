produtos = [
    {"id": 1, "nome": "Teclado", "preço": 100},
    {"id": 2, "nome": "Mouse", "preço": 80},
    {"id": 3, "nome": "Monitor", "preço": 300}
]
for c in range(len(produtos)):
    print(produtos[c])
    n = input('Deseja corrigir preco de um desses produtos ?')
    if n == 'S':
        produtos.remove['preço'][c]
        produtos.append(int(input('Qual Deseja q seja o novo')))
print(produtos)