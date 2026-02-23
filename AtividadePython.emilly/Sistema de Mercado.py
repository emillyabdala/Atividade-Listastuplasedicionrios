#CADASTRO
print ("Vamos cadastrar seus produtos:")

produtos = []
precos = []

produto = input("Informe o produto: ")
produtos.append(produto)
produto = input("Informe o produto: ")
produtos.append(produto)
produto = input("Informe o produto: ")
produtos.append(produto)
produto = input("Informe o produto: ")
produtos.append(produto)

print ("Seus produtos: ", produtos)

preco = float(input(f" Preço {produtos[0]}: ").replace(",", "."))
precos.append(preco)
preco = float(input(f"Preço {produtos[1]}: ").replace(",", "."))
precos.append(preco)
preco = float(input(f"Preço {produtos[2]}: ").replace(",", "."))
precos.append(preco)
preco = float(input(f"Preço {produtos[3]}: ").replace(",", "."))
precos.append(preco)

#EXIBIÇÃO

print ("Preço dos produtos: ", precos)

print ("Lista do supermercado")
for i in range(4): 
 print(f"Produto: {produtos[i]} - Valor: {precos[i]}")
for i in range(1):
 print(f"Primeiro produto: {produtos[0]} - Valor: {precos[0]} ")
 print(f"Ultimo produto: {produtos[3]} - Valor: {precos[3]}")


soma= precos[0] + precos[3]
print(f"Valor total da compra:", soma)

#ALTERÇÃO

produtos[1] = input("Por gentileza informe o novo produto: ")

print("Lista de produtos:",produtos)






