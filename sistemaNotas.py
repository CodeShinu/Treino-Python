print("Bem-Vindo Aluno")
print("-"*30)

nomeAluno = input("Digite seu nome: ")
print(f"Bem-Vindo, {nomeAluno}")
print("-"*30)

cursos = ["ADS", "Ciencia da Comp.", "Arquitetura"]
curso = input("Digite o curso qual quer adicionar as notas: ")
print(f"Entrando na area do curso - {curso}")
print("-"*30)

n1 = float(input("Digite a nota da N1: "))
n2 = float(input("Digite a nota da N2: "))
n3 = float(input("Digite a nota da N3: "))
n4 = float(input("Digite a nota da N4: "))

media = (n1 + n2 + n3 + n4) / 4

print(f"Sua media é {media:.2f}")

if media >= 6:
    print(f"Voce {nomeAluno} foi aprovado")
elif media >= 5:
    print(f"Voce esta de recuperação")
else:
    print(f"Voce {nomeAluno} foi reprovado")