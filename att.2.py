#Escreva algoritmos que mostra
#os numeros impares entre 1 e 20

import streamlit as st
import time

st.title("Atividade: 2 ")

st.header("Laço de repetição: For")
if st.button("Iniciar Contagem"):
    for i in range (1,21,2):
        st.info(i)
        time.sleep(1)
    st.header("FIM")


