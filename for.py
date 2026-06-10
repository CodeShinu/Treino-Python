for n in range(1, 101):
    print(f"isto é um loop e estou na {n}° vez")
    print(f"hello\n")
    
print("-"*30)

soma = 0
for n in range(1, 11):
    soma += 1
    
print(f"A soma total é {soma}")

print("-"*30)

print("°Lista de frutas°")
frutas = ["banana", "maçã", "uva", "pera"]
for f in frutas:
    print(f)
    
print("-"*30)
    
nome = "Kaua Carlos"
for letra in nome:
    print(letra)
    
print("-"*30)

numeros = [5, 8, 2, 9, 0, 1, 3, 4]
for n in numeros:
    if n % 2 != 0:
        continue
    print(f"O numero {n} é par")
    
print("-"*30)

print("Meus Dados")
dados = {"nome":"Kaua Carlos", "inscritos":10, "categoria":"programação"}

for c, v in dados.items():
    print(f"{c}: {v}")
    
print("-"*30)

numeros = [5, 8, 2, 9, 0, 1, 3, 4]
for n in numeros:
    if n % 2 != 0:
        continue
    print(f"O numero {n} é par")
    
print("-"*30)