import streamlit as st
import ollama
import requests
import subprocess

# ======================================================
# 🔍 Verificar si Ollama está activo
# ======================================================
def is_ollama_running():
    try:
        r = requests.get("http://localhost:11434/api/tags", timeout=2)
        return r.status_code == 200
    except requests.exceptions.RequestException:
        return False

def start_ollama_service():
    try:
        subprocess.Popen(["ollama", "serve"], creationflags=subprocess.CREATE_NEW_CONSOLE)
        return True
    except Exception:
        return False

# ======================================================
# 🧠 Configuración de la app Streamlit
# ======================================================
st.set_page_config(page_title="Chat IA Local con Memoria", page_icon="🤖", layout="centered")

st.title("🤖 Chat IA Local con Memoria (Ollama + Streamlit)")

# ======================================================
# 💾 Estado de la conversación
# ======================================================
if "messages" not in st.session_state:
    st.session_state["messages"] = []  # lista de dicts: {"role": "user"/"assistant", "content": texto}

# ======================================================
# ⚠️ Verificar servicio Ollama
# ======================================================
if not is_ollama_running():
    st.error("⚠️ Ollama no está corriendo. Intenta iniciarlo manualmente o haz clic en el botón de abajo.")
    if st.button("Iniciar Ollama ahora"):
        if start_ollama_service():
            st.info("⏳ Iniciando servicio Ollama... espera unos segundos y recarga la página.")
        else:
            st.error("❌ No se pudo iniciar Ollama automáticamente. Abre PowerShell y ejecuta: `ollama serve`")
    st.stop()

# ======================================================
# 💬 Mostrar historial de chat
# ======================================================
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ======================================================
# 🧩 Entrada del usuario
# ======================================================
if prompt := st.chat_input("Escribe tu mensaje..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Generando respuesta..."):
        try:
            response = ollama.chat(
                model="llama3",
                messages=st.session_state["messages"]
            )
            answer = response["message"]["content"]
            st.session_state["messages"].append({"role": "assistant", "content": answer})
        except Exception as e:
            answer = f"❌ Error al conectar con Ollama: {e}"
            st.session
