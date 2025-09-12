#Escrever um programa de computador que solicite do usuário 3 notas e, ao final, 
# apresente a média e mostre para o usuário se o aluno está aprovado, em recuperação ou reprovado.
#  Considere que para aprovação, deve-se obter média maior ou igual a 7, para ser reprovado, a média deve ser menor que 4.

import streamlit as st



st.title("atividade: 9")
st.header("Escrever um programa de computador que solicite do usuário 3 notas e, ao final,apresente a média e mostre para o usuário se o aluno está aprovado, em recuperação ou reprovado.")

QUANTIDADE_NOTAS = 3

soma = 0

for i in range(QUANTIDADE_NOTAS):
    notas = st.number_input(f"digite a {i+1} nota:")
    soma = soma + notas
media = soma / QUANTIDADE_NOTAS

if  media >= 7:
    st.success("aprovado")
elif media >=4:
    st.warning("Recuperaçao") 
else:
    st.error("reprovado")       
