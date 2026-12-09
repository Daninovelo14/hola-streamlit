import pandas as pd
import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Hola mundo de Daniela", page_icon="👋")
st.title("Hola mundo de Daniela")

# 1. Saludo personalizado
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Gracias por visitar mi app.")

# 2. Control deslizante que cambia una gráfica de barras
st.header("2. Gráfica de barras")
factor = st.slider("Mueve el control para cambiar las barras", min_value=1, max_value=10, value=5)
datos = pd.DataFrame(
    {"Valor": [1 * factor, 3 * factor, 2 * factor, 4 * factor]},
    index=["Lunes", "Martes", "Miércoles", "Jueves"],
)
st.bar_chart(datos)

# 3. Mapa con un punto en Mérida, Yucatán
st.header("3. Mapa")
merida = pd.DataFrame({"lat": [20.9674], "lon": [-89.5926]})
st.map(merida, zoom=11)
st.caption("Mérida, Yucatán")

# 4. Botón que lanza globos
st.header("4. Celebración")
if st.button("¡Lanzar globos! 🎈"):
    st.balloons()

# 5. Datos curiosos de Yucatán
st.header("5. Datos curiosos de Yucatán")
datos_curiosos = [
    "☄️ El asteroide que hace unos 66 millones de años contribuyó a la extinción "
    "de los dinosaurios cayó en Yucatán: su cráter lleva el nombre de Chicxulub.",
    "💧 Yucatán casi no tiene ríos en la superficie: el agua corre bajo tierra "
    "y aflora en miles de cenotes.",
    "🏛️ Chichén Itzá, en Yucatán, fue elegida en 2007 como una de las "
    "Nuevas Siete Maravillas del Mundo.",
]
for dato in datos_curiosos:
    st.info(dato)
