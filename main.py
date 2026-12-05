import streamlit as st

st.set_page_config(page_title="ML · Obesidad", page_icon="🥗", layout="wide")

pg = st.navigation([
    st.Page("formClassifier.py", title="Modelo Clasificación"),
    st.Page("formRegression.py", title="Modelo Regresión"),
])
pg.run()
