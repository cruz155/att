import streamlit as st
import time

st.title("Contagem")
st.header("Laço de repetição - For")

st.write("Escrever um algoritmo que solicite ao usúario um numero e "  )
"faça a contagem regressiva a partir do número informado até o número 1,"\
"aguardando um segundo para exibir cada número"
         

n1 = st.number_input("Digite um numero: n" ,step=1)



if st.button("INICIAR"):
    for i in range(n1,0,-1):
        st.info(i)
        time.sleep(1)

