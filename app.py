import os

import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI

from config import MODELOS, TEMPERATURE
from rag import contar_documentos

st.set_page_config(page_title="101_SpecLab", page_icon="🧭", layout="wide")
st.title("101_SpecLab")
st.caption("Asistente para definir productos de software")


def iniciar_estado() -> None:
    """Inicializa la información que vive solo durante esta sesión de Streamlit."""
    valores = {
        "mensajes": [{
            "rol": "assistant",
            "contenido": "Soy SpecLab, tu asistente para definir productos de software. Cuéntame qué aplicación quieres crear.",
            "fase": "producto"}],
        "fase": "producto",
        "preferencias_tecnicas": [],
        "prd": None,
        "prd_markdown": None,
        "documento_tecnico": None,
        "documento_tecnico_markdown": None,
        "historias_csv": None,
        "fuentes_recuperadas": [],
        "documento_tecnico_pendiente": False,
        "prd_pendiente": False,
        "error": None,
        "mensaje_exito": None}
    for clave, valor in valores.items():
        st.session_state.setdefault(clave, valor)


iniciar_estado()

# ---------------- BARRA LATERAL ----------------
with st.sidebar:
    st.header("Configuración")

    api_key = os.environ.get("GOOGLE_API_KEY", "")
    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
    except Exception:
        pass

    if api_key == "":
        api_key = st.text_input("API key de Google (Gemini)", type="password")
    else:
        st.write("Se está usando la API key del servidor")

    modelo = st.selectbox("Modelo", MODELOS)
    temperatura = st.slider("Temperatura", 0.0, 1.0, TEMPERATURE, 0.1)

    st.divider()
    st.subheader("Base documental")
    num_documentos = contar_documentos()
    if num_documentos > 0:
        st.success(f"Hay {num_documentos} documentos indexados")
    else:
        st.warning("No hay base documental. Hay que indexar el corpus.")
        if st.button("Indexar corpus"):
            if api_key.strip() == "":
                st.session_state.error = "Introduce la API key para poder indexar"
            else:
                from indexador import indexar
                try:
                    with st.spinner("Indexando el corpus, puede tardar un poco..."):
                        total = indexar(api_key.strip())
                    st.session_state.mensaje_exito = f"Corpus indexado: {total} documentos"
                except Exception as e:
                    st.session_state.error = "Error al indexar el corpus: " + str(e)
            st.rerun()

    st.divider()
    if st.session_state.fase == "producto":
        st.info("Fase actual: 1. Definición del producto (PRD)")
    else:
        st.info("Fase actual: 2. Preferencias técnicas")

    if st.session_state.prd_pendiente:
        st.warning("Hay cambios en la conversación que todavía no están en el PRD")
    if st.session_state.documento_tecnico_pendiente:
        st.warning("El documento técnico está pendiente de actualizar")

    if st.button("Reiniciar sesión"):
        st.session_state.clear()
        st.rerun()

# Modelo creado una vez leída la configuración.
llm = None
if api_key.strip():
    llm = ChatGoogleGenerativeAI(
        model=modelo,
        google_api_key=api_key.strip(),
        temperature=float(temperatura),
        max_retries=2)
