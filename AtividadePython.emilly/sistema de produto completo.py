produtos = []
estoque = {}

quantidade_produtos = int(input("Quantos produtos deseja cadastrar? "))
for i in range(quantidade_produtos):
    print(f"\n produto {i+1}")
    nome = input("Nome do produto:")
    preco = float(input("Preço do produto: R$"))
    quantidade = int(input("Quantidade do produto em estoque:"))

    tupla = (nome, preco)
    produtos.append(tupla)

    estoque[nome] = quantidade

print("\n Lista de produtos:")
for produto in produtos:
    print(f"Produto: {produto[0]} - R$ {produto[1]:.2f}")
print("\n Estoque")
for nome, quantidade in estoque.items():
    print(f"{nome}: {quantidade} quantidades")

print("\n Informações")
for produto in produtos:
    print(f"Produto: {produto[0]} , Preço: R$ {produto[1]:.2f} , Quantidade: {estoque[produto[0]]} unidades")