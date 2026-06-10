notas = []

for i in range (4):
    while True:
        nota = float(input(f"Digite a nota N{i+1}: "))
        if nota > 10 or nota < 0:
            print("Nota invalida")
        else:
            notas.append(nota)
            break
        

print(notas)
print(sum(notas))
print(len(notas))
print(sum(notas)/len(notas))