import streamlit as st
import pandas as pd

from utils import NIVELES, cargar_modelos, cargar_metricas, formulario

modelos = cargar_modelos("clf")
metricas = cargar_metricas("metricas_clasificacion.json")

st.title("Predicción del nivel de obesidad")
st.caption("Modelos de **clasificación** entrenados con hábitos alimenticios y condición física "
           "(UCI · México, Perú y Colombia).")

nombre = st.text_input("Nombre", "")
st.divider()
entrada = formulario()

if st.button("Predecir nivel de obesidad", type="primary"):
    st.subheader("Resultados de la predicción")
    st.write(f"Estimado(a) {nombre or 'usuario'}, estos son los resultados de cada modelo:")

    filas = []
    for nombre_modelo, modelo in modelos.items():
        pred = modelo.predict(entrada)[0]
        filas.append({
            "Modelo": nombre_modelo,
            "Nivel de obesidad predicho": NIVELES.get(pred, pred),
            "Accuracy en prueba": metricas.loc[nombre_modelo, "accuracy"],
        })
    resultado = pd.DataFrame(filas).sort_values("Accuracy en prueba", ascending=False)
    st.dataframe(resultado, hide_index=True, width="stretch")

    mejor = resultado.iloc[0]
    st.success(f"Modelo recomendado: **{mejor['Modelo']}** → {mejor['Nivel de obesidad predicho']}")

    mejor_modelo = modelos[mejor["Modelo"]]
    if hasattr(mejor_modelo, "predict_proba"):
        probas = pd.Series(mejor_modelo.predict_proba(entrada)[0], index=mejor_modelo.classes_)
        probas.index = [NIVELES.get(i, i) for i in probas.index]
        st.markdown("**Probabilidad por categoría**")
        st.bar_chart(probas)

st.divider()
st.subheader("Métricas de los modelos")
st.dataframe(metricas.rename(columns={
    "accuracy": "Accuracy", "f1_macro": "F1 macro",
    "cv_accuracy_media": "CV accuracy (media)", "cv_accuracy_std": "CV desv."}),
    width="stretch")
