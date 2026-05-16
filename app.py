import streamlit as st

# Configuración de la página
st.set_page_config(page_title="CAPM Calculator", layout="centered")

# Sidebar con colores personalizados
st.sidebar.markdown(
    "<h2 style='color:lightblue;'>Parámetros CAPM</h2>", unsafe_allow_html=True
)

# Inputs en el sidebar
rf = st.sidebar.number_input("Tasa libre de riesgo (Rf)", value=0.02, format="%.4f")
beta = st.sidebar.number_input("Beta (β)", value=1.0, format="%.2f")
rm = st.sidebar.number_input("Rendimiento del mercado (Rm)", value=0.08, format="%.4f")

# Botón con estilo naranja intenso
if st.sidebar.button("Calcular CAPM", help="Haz clic para calcular"):
    # Fórmula CAPM: Re = Rf + β(Rm - Rf)
    re = rf + beta * (rm - rf)

    # Resultado en recuadro con fondo negro y letras blancas
    st.markdown(
        f"<div style='background-color:black; color:white; padding:20px; border-radius:10px;'>"
        f"<h3>Rendimiento esperado (Re): {re:.4%}</h3>"
        "</div>",
        unsafe_allow_html=True,
    )

    # Mensaje de éxito en verde fuerte
    st.success("✅ Cálculo realizado con éxito", icon="💹")