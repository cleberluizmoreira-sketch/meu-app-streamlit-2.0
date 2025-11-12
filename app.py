import streamlit as st
import pandas as pd

st.set_page_config(page_title="Meu App Streamlit", page_icon="💻", layout="centered")

st.title("💻 Meu Primeiro App no Streamlit Cloud")
st.write("Bem-vindo ao meu aplicativo hospedado na nuvem!")

# Exemplo de dataframe
dados = pd.DataFrame({
    "Produto": ["Notebook", "Mouse", "Teclado", "Monitor"],
    "Preço": [3500, 120, 200, 900]
})

st.dataframe(dados)

st.success("Implantação configurada com sucesso! 🚀")
