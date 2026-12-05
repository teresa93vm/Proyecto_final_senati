# Predicción de obesidad con Machine Learning

Proyecto final – Seminario de práctica.
Estima el **nivel de obesidad** (clasificación) y el **peso en kg** (regresión) a partir de hábitos alimenticios y condición física.

**Dataset:** Estimation of Obesity Levels Based on Eating Habits and Physical Condition (UCI, CC BY 4.0) · 2 111 registros.

## Estructura
```
Data/                  → ObesityDataSet.csv
01. Regresion.ipynb    → EDA + 4 modelos de regresión
02. Clasificacion.ipynb→ EDA + 4 modelos de clasificación
Modelos/               → modelos .joblib y métricas .json (los genera cada notebook)
main.py                → navegación de la app
formClassifier.py      → página de clasificación
formRegression.py      → página de regresión
utils.py               → formulario y carga de modelos
requirements.txt
```

## Ejecutar en local
```bash
pip install -r requirements.txt
streamlit run main.py
```
Si quieres reentrenar los modelos, ejecuta los dos notebooks (de arriba hacia abajo) desde esta carpeta.

## Publicar en Streamlit Community Cloud
1. Sube la carpeta a un repositorio público de GitHub (incluye `Modelos/` y `Data/`).
2. Entra a https://share.streamlit.io e inicia sesión con GitHub.
3. **Create app** → elige el repositorio → *Main file path*: `main.py` → **Deploy**.
4. Copia la URL pública y pégala en el informe.

> Los modelos se guardaron con scikit-learn 1.9.1; `requirements.txt` fija esa versión para que se carguen sin errores.
