#escreva um algoritmo que solicite ao usuario a nota de um aluno
#caso seja menor que 0 ou maior que 10, mostre a pergunta novamente
# mostre a nota informada pelo usuario

nota = float(input("escreva a nota do aluno: "))

while True:
    nota = float(input("digite a nota:"))
    if nota >= 10 or nota <= 10:
        break
print(f"nota: {nota}")   


    