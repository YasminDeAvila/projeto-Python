print("Bem-vindo, professor(a)!")

quantidade_alunos = int(input("Quantos alunos serão cadastrados no sistema? "))

if quantidade_alunos <= 0:
    print(f"Por favor, coloque um número positivo.")
else: 
    print(f"Foi escolhido {quantidade_alunos} alunos para cadastrar no sistema.")


alunos = []
i = 1
while i <= quantidade_alunos:
    print(f"\n------Aluno {i}------")

    nome = input("\nDigite o nome do aluno: ")
    nota1 = float(input("\nDigite a primeira nota: "))
    nota2 = float(input("\nem seguida, digite a segunda nota: "))
    nota3 = float(input("\nPor fim, digite a última nota: "))

    media_das_notas = (nota1 + nota2 + nota3) / 3
  
    aluno = {
        "nome": nome,
        "nota1": nota1, 
        "nota2": nota2,
        "nota3": nota3,
        "media": media_das_notas
        
    }
    alunos.append(aluno)
    i = i + 1

    print(f"\nNotas: {nota1}, {nota2}, {nota3}")

   
print("\n------Boletim dos Alunos------")
for aluno in alunos:

    print(f'\nAluno: {aluno["nome"]}')
    print(f'\nNotas: {aluno["nota1"]}, {aluno["nota2"]}, {aluno["nota3"]}')
    print(f'Média  das notas: {aluno["media"]:.2f}')

    if aluno["media"] >= 7.0:
        print("\n O aluno está aprovado(a). Parabéns! 🎉")
    elif aluno["media"] >= 5.0:
        print("\n O aluno está de recuperação 😬")
    else:
        print("\n O aluno está reprovado(a) 😥")
    

print("---------------------")





