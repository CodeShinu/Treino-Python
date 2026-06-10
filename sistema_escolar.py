nomeAluno = input("Digite seu nome: ")
print(f"Bem-Vindo, {nomeAluno}")
print("="*30)

N1 = 0
N2 = 0
N3 = 0
N4 = 0

media = 0
    
while True:
    print("1 - Adicionar notas")
    print("2 - Ver media")
    print("3 - Ver situação")
    print("4 - Ver boletim")
    print("5 - Sair")
    print("="*30)
    
    opcao = input("Escolha: ")
    
    if opcao == "1":
        print("====ADICIONAR NOTAS====")
        
        while True:
            N1 = float(input("Adicionar nota N1: "))
            if N1 > 10 or N1 < 0:
                print("Nota invalida")
            else:
                break
            
        while True:
            N2 = float(input("Adicionar nota N2: "))
            if N2 > 10 or N2 < 0:
                print("Nota invalida")
            else:
                break

        while True:
            N3 = float(input("Adicionar nota N3: "))
            if N3 > 10 or N3 < 0:
                print("Nota invalida")
            else:
                break    
                
        while True:       
            N4 = float(input("Adicionar nota N4: "))
            if N4 > 10 or N4 < 0:
                print("Nota invalida")
            else:
                break
                
            print("Notas adicionadas com sucesso!")
            print("="*30)
    
    if opcao == "2":
        print("====MEDIA====")
        
        media = (N1 + N2 + N3 + N4) / 4
        print(f"Sua media é igual {media}")
        print("="*30)
        
    if opcao == "3":
        print("====SITUAÇÃO====")
        
        if media >= 6:
            print(f"Voce passou com a media igual a {media}")
        elif media == 5:
            print(f"Voce ficou de recuperação com media igual a {media}")
        else:
            print(f"Voce foi reprovado com media igual a {media}")
        print("="*30)
    
    if opcao == "4":
        print("====BOLETIM====")
        
        print(f"Aluno: {nomeAluno}")
        print(f"Nota N1: {N1}")
        print(f"Nota N2: {N2}")
        print(f"Nota N3: {N3}")
        print(f"Nota N4: {N4}")
        
        print(f"Media: {media}")
        print("="*30)
    
    if opcao == "5":
        print("Saindo...")
        print("="*30)
        break