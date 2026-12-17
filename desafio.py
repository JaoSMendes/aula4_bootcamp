import csv

excel: str = "exemplo.csv"

arquivo: list = []

with open(excel, mode='r', encoding='utf-8') as f:
    leitor = csv.DictReader(f)

    for c in leitor:
        arquivo.append(c)
        
print(arquivo)