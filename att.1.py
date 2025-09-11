# Escrever um algoritmo que mostra 
# os números pares entre 100 a 120

import streamlit as st
import time

st.title("Atividade: 1")

st.header("Laço de repetição: For")

for i in range (100,121, 2):
    st.info(i)
    time.sleep(2)



st.sucess("FIM")


