print("¬BEM-VIDO AO SIMULADOR DE TABUADA¬")
print("°"*40)

while True:

    print("1 - Tabuada")
    print("2 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        print("Você escolheu 1")
        
        print("-"*70)
        
        jogador = input("Digite seu nome: ")
        Numero = int(input(f"{jogador} digite um numero: "))
        final = int(input(f"{jogador} digite um numero ate qual vc queira que a tabuada va: "))
        
        print("-"*70)   
        
        for numeros in range(1, final + 1):
            print(f"{Numero} x {numeros} = {Numero * numeros}")
            
        print("-"*70)

    elif opcao == "2":
        print("Saindo...")
        break

