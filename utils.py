"""Funciones compartidas por las dos páginas de la app (formulario y carga de modelos)."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st
from joblib import load

BASE = Path(__file__).parent
MODELOS_DIR = BASE / "Modelos"

NIVELES = {
    "Insufficient_Weight": "Peso insuficiente",
    "Normal_Weight": "Peso normal",
    "Overweight_Level_I": "Sobrepeso nivel I",
    "Overweight_Level_II": "Sobrepeso nivel II",
    "Obesity_Type_I": "Obesidad tipo I",
    "Obesity_Type_II": "Obesidad tipo II",
    "Obesity_Type_III": "Obesidad tipo III",
}


@st.cache_resource
def cargar_modelos(prefijo: str) -> dict:
    """Carga todos los .joblib que empiecen con el prefijo (clf_ o reg_)."""
    modelos = {}
    for archivo in sorted(MODELOS_DIR.glob(f"{prefijo}_*.joblib")):
        nombre = archivo.stem.replace(f"{prefijo}_", "")
        modelos[nombre] = load(archivo)
    return modelos


@st.cache_data
def cargar_metricas(nombre_archivo: str) -> pd.DataFrame:
    with open(MODELOS_DIR / nombre_archivo, encoding="utf-8") as f:
        return pd.DataFrame(json.load(f)).T.round(3)


def formulario(incluir_talla: bool = True) -> pd.DataFrame:
    """Dibuja el formulario de hábitos y devuelve un DataFrame con los nombres de columnas del dataset."""
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**Datos personales**")
        genero = st.selectbox("Género", ["Femenino", "Masculino"])
        edad = st.number_input("Edad (años)", 14, 70, 25)
        talla = st.number_input("Talla (m)", 1.40, 2.10, 1.70, step=0.01)
        historial = st.selectbox("¿Familiar con sobrepeso?", ["Sí", "No"])
        fuma = st.selectbox("¿Fuma?", ["No", "Sí"])
    with c2:
        st.markdown("**Alimentación**")
        favc = st.selectbox("¿Come comida alta en calorías con frecuencia?", ["Sí", "No"])
        fcvc = st.selectbox("Verduras en las comidas", ["Nunca", "A veces", "Siempre"], index=1)
        ncp = st.selectbox("Comidas principales al día", ["1 a 2", "3", "Más de 3"], index=1)
        caec = st.selectbox("¿Come entre comidas?", ["No", "A veces", "Frecuentemente", "Siempre"], index=1)
        agua = st.selectbox("Agua al día", ["Menos de 1 L", "Entre 1 y 2 L", "Más de 2 L"], index=1)
        calc = st.selectbox("Consumo de alcohol", ["No", "A veces", "Frecuentemente", "Siempre"], index=1)
    with c3:
        st.markdown("**Estilo de vida**")
        scc = st.selectbox("¿Controla las calorías que consume?", ["No", "Sí"])
        faf = st.selectbox("Actividad física semanal",
                           ["Ninguna", "1 a 2 días", "2 a 4 días", "4 a 5 días"], index=1)
        tue = st.selectbox("Uso diario de dispositivos (celular, PC, TV)",
                           ["0 a 2 horas", "3 a 5 horas", "Más de 5 horas"], index=1)
        mtrans = st.selectbox("Medio de transporte habitual",
                              ["Transporte público", "Caminando", "Automóvil", "Moto", "Bicicleta"])

    si_no = {"Sí": "yes", "No": "no"}
    frec = {"No": "no", "A veces": "Sometimes", "Frecuentemente": "Frequently", "Siempre": "Always"}
    datos = {
        "Age": [float(edad)],
        "Gender": ["Female" if genero == "Femenino" else "Male"],
        "Height": [float(talla)],
        "CALC": [frec[calc]],
        "FAVC": [si_no[favc]],
        "FCVC": [{"Nunca": 1.0, "A veces": 2.0, "Siempre": 3.0}[fcvc]],
        "NCP": [{"1 a 2": 1.0, "3": 3.0, "Más de 3": 4.0}[ncp]],
        "SCC": [si_no[scc]],
        "SMOKE": [si_no[fuma]],
        "CH2O": [{"Menos de 1 L": 1.0, "Entre 1 y 2 L": 2.0, "Más de 2 L": 3.0}[agua]],
        "family_history_with_overweight": [si_no[historial]],
        "FAF": [{"Ninguna": 0.0, "1 a 2 días": 1.0, "2 a 4 días": 2.0, "4 a 5 días": 3.0}[faf]],
        "TUE": [{"0 a 2 horas": 0.0, "3 a 5 horas": 1.0, "Más de 5 horas": 2.0}[tue]],
        "CAEC": [frec[caec]],
        "MTRANS": [{"Transporte público": "Public_Transportation", "Caminando": "Walking",
                    "Automóvil": "Automobile", "Moto": "Motorbike", "Bicicleta": "Bike"}[mtrans]],
    }
    return pd.DataFrame(datos)
