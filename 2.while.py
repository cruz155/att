import streamlit as st 

st.title("laço de repetição - while")

nota = st.number_input("Digite uma nota", step=1)

if st.button("verificar"):
    if nota < 0 or nota > 10:
        st.warning("A nota deve ser entre 0 e 10.")
else:
    st.info(f"Nota: {nota}")        