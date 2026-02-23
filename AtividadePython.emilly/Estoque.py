estoque = []

for i in range(4):
    nome = input("Informe o nome do produto: ")
    quantidade = int(input(f"Informe a quantidade em estoque de {nome}: "))
    estoque.append([nome, quantidade])

print("\nEstoque cadastrado:")
for produto in estoque:
    print(f"{produto[0]}: {produto[1]} unidades")

print(f"Produtos em estoque: {len(estoque)}")