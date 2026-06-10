contador = 0
while contador <= 8:
    print(f"O contador esta no valor {contador}")
    contador +=1
    
print("-"*30)

while True:
    numero = int(input("Digite um numero par: "))
    if numero %2 == 0:
        print("Voce digitou um numero par. Obrigado!")
        break
    else:
        print("Voce digitou um numero par. Burro!")
        
print("-Acabou o programa-")
        
print("-"*30)

contador = 0
while contador <= 10:
    print(contador)
    contador +=1