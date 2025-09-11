import streamlit as st

n1 = st.number_input("Digite um número:\n", step=1)
n2 = st.number_input("Digite um segundo número:\n", step=1)
n3 = st.number_input("Digite um terceiro número:\n", step=1)
n4 = st.number_input("Digite um quarto número:\n", step=1)
n5 = st.number_input("Digite um quinto número:\n", step=1)

if st.button("INICIAR"):
    st.write(f"O primeiro número")
st.write(f"O segundo número")
st.write(f"O terceiro número")
st.write(f"O quarto número")
st.write(f"O quinto número")
S= n1+n2+n3+n4+n5
st.write(F"a soma de todos os números resulta em: {S}")







