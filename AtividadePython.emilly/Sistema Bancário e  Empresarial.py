print("Bem vindo, vamos cadastrar seus dados:")
nome = input("Informe seu nome: ")
numero = input("Informe sua conta: ")

saldo = input("Informe seu saldo: ")
saldo = saldo.replace(".", "").replace(",", ".")
saldo = float(saldo)
conta = (nome,numero,saldo)

print("Tupla completa:",conta)
print("Nome:",conta[0])
print("Saldo em conta R$:", conta[2])