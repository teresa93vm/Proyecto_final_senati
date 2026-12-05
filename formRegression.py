import streamlit as st
import pandas as pd

from utils import cargar_modelos, cargar_metricas, formulario

modelos = cargar_modelos("reg")
metricas = cargar_metricas("metricas_regresion.json")

st.title("Predicción del peso corporal")
st.caption("Modelos de **regresión** que estiman el peso (kg) a partir de talla, edad y hábitos de vida.")

nombre = st.text_input("Nombre", "")
st.divider()
entrada = formulario()

if st.button("Predecir peso", type="primary"):
    st.subheader("Resultados de la predicción")
    st.write(f"Estimado(a) {nombre or 'usuario'}, estos son los resultados de cada modelo:")

    talla = float(entrada["Height"].iloc[0])
    filas = []
    for nombre_modelo, modelo in modelos.items():
        peso = float(modelo.predict(entrada)[0])
        filas.append({
            "Modelo": nombre_modelo,
            "Peso predicho (kg)": round(peso, 1),
            "IMC estimado": round(peso / talla**2, 1),
            "R² en prueba": metricas.loc[nombre_modelo, "R2"],
            "Error medio (MAE, kg)": metricas.loc[nombre_modelo, "MAE"],
        })
    resultado = pd.DataFrame(filas).sort_values("R² en prueba", ascending=False)
    st.dataframe(resultado, hide_index=True, width="stretch")

    mejor = resultado.iloc[0]
    st.success(f"Modelo recomendado: **{mejor['Modelo']}** → {mejor['Peso predicho (kg)']} kg "
               f"(se equivoca ±{mejor['Error medio (MAE, kg)']} kg en promedio)")

st.divider()
st.subheader("Métricas de los modelos")
st.dataframe(metricas.rename(columns={
    "R2": "R²", "cv_R2_media": "CV R² (media)", "cv_R2_std": "CV desv."}),
    width="stretch")
