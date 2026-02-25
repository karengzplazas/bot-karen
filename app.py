import streamlit as st
import urllib.parse

# --- Configuración general ---
st.set_page_config(
    page_title="Asistente de Proyectos | Karen Gómez",
    page_icon="🤖",
    layout="centered"
)

# --- Selector de idioma ---
idioma = st.radio("🌐 Selecciona idioma / Choose language", ["Español", "English"])

# --- Diccionario de textos ---
textos = {
    "Español": {
        "titulo": "🤖 Asistente de Proyectos",
        "intro": "Hola 👋 soy el asistente automático de Karen Gómez. "
                 "En menos de **2 minutos** evaluamos tu proyecto y te indico el siguiente paso.",
        "servicio": "¿Qué tipo de ayuda necesitas?",
        "descripcion": "Describe brevemente tu proyecto (objetivo y tipo de datos)",
        "plazo": "¿En qué plazo lo necesitas?",
        "datos": "¿Tienes datos disponibles?",
        "boton": "Evaluar mi proyecto",
        "proximo": "Próximo paso",
        "resumen": "📋 Resumen de tu proyecto",
        "warning": "✍️ Por favor, describe tu proyecto con al menos 20 caracteres.",
        "success": "✅ Proyecto recibido. Parece viable."
    },
    "English": {
        "titulo": "🤖 Project Assistant",
        "intro": "Hello 👋 I’m Karen Gómez’s automatic assistant. "
                 "In less than **2 minutes** we’ll evaluate your project and I’ll suggest the next step.",
        "servicio": "What kind of help do you need?",
        "descripcion": "Briefly describe your project (goal and type of data)",
        "plazo": "When do you need it?",
        "datos": "Do you already have data?",
        "boton": "Evaluate my project",
        "proximo": "Next step",
        "resumen": "📋 Project summary",
        "warning": "✍️ Please describe your project with at least 20 characters.",
        "success": "✅ Project received. It looks feasible."
    }
}

# --- Encabezado dinámico ---
st.title(textos[idioma]["titulo"])
st.write(textos[idioma]["intro"])
st.divider()
st.subheader("Empecemos 👇" if idioma == "Español" else "Let's start 👇")

# --- Preguntas del bot ---
servicio = st.selectbox(
    textos[idioma]["servicio"],
    [
        "Análisis de datos / estadística" if idioma == "Español" else "Data analysis / statistics",
        "Visualización / dashboards" if idioma == "Español" else "Visualization / dashboards",
        "Machine learning / modelos predictivos" if idioma == "Español" else "Machine learning / predictive models",
        "Asesoría académica / tesis" if idioma == "Español" else "Academic support / thesis",
        "Otro" if idioma == "Español" else "Other"
    ]
)

otro_servicio = ""
if servicio in ["Otro", "Other"]:
    otro_servicio = st.text_input("Por favor, especifica:" if idioma == "Español" else "Please specify:")

descripcion = st.text_area(textos[idioma]["descripcion"])
urgencia = st.selectbox(
    textos[idioma]["plazo"],
    [
        "Menos de una semana" if idioma == "Español" else "Less than a week",
        "1–2 semanas" if idioma == "Español" else "1–2 weeks",
        "Más de un mes" if idioma == "Español" else "More than a month"
    ]
)
datos = st.selectbox(
    textos[idioma]["datos"],
    [
        "Sí, listos" if idioma == "Español" else "Yes, ready",
        "Sí, pero necesitan limpieza" if idioma == "Español" else "Yes, but need cleaning",
        "No todavía" if idioma == "Español" else "Not yet"
    ]
)

# --- Acción principal ---
if st.button(textos[idioma]["boton"]):
    if descripcion.strip() == "" or len(descripcion.strip()) < 20:
        st.warning(textos[idioma]["warning"])
    else:
        st.success(textos[idioma]["success"])

        # Resumen
        st.write(f"### {textos[idioma]['resumen']}")
        st.write(f"- Servicio: {servicio if servicio not in ['Otro','Other'] else otro_servicio}")
        st.write(f"- Plazo: {urgencia}")
        st.write(f"- Datos: {datos}")
        st.write(f"- Descripción: {descripcion}")

        # Mensaje para WhatsApp
        mensaje = f"""
Hola Karen 👋
Vengo desde tu página web y ya completé el asistente automático.

🔹 Servicio: {servicio if servicio not in ['Otro','Other'] else otro_servicio}
🔹 Proyecto: {descripcion}
🔹 Plazo: {urgencia}
🔹 Datos disponibles: {datos}

¿Podemos conversar para avanzar?
""" if idioma == "Español" else f"""
Hello Karen 👋
I came from your website and completed the automatic assistant.

🔹 Service: {servicio if servicio not in ['Other','Otro'] else otro_servicio}
🔹 Project: {descripcion}
🔹 Deadline: {urgencia}
🔹 Data available: {datos}

Can we talk to move forward?
"""

        mensaje_codificado = urllib.parse.quote(mensaje)
        whatsapp_url = f"https://wa.me/573007260562?text={mensaje_codificado}"

        st.write(f"### {textos[idioma]['proximo']}")
        st.markdown(f"[📲 WhatsApp]({whatsapp_url})", unsafe_allow_html=True)

# --- Sidebar con estilo de marca ---
st.sidebar.image("Karen.png", caption="Karen Gómez Plazas", width=220)

st.markdown(
    """
    <style>
    /* Fondo del sidebar */
    [data-testid="stSidebar"] {
        background-color: #f5f5f5;
    }

    /* Títulos y texto */
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3, 
    [data-testid="stSidebar"] p {
        color: #2c3e50;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Links */
    [data-testid="stSidebar"] a {
        color: #0077b6;
        font-weight: bold;
        text-decoration: none;
    }
    [data-testid="stSidebar"] a:hover {
        color: #023e8a;
        text-decoration: underline;
    }

    /* Botones principales */
    div.stButton > button {
        background-color: #0077b6;
        color: white;
        border-radius: 8px;
        border: none;
        font-weight: bold;
    }
    div.stButton > button:hover {
        background-color: #023e8a;
        color: #ffffff;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Contenido del sidebar
st.sidebar.markdown("**✨ Transformando datos en decisiones claras**")
st.sidebar.markdown("[🌐 Portafolio](https://karengzplazas.github.io/)")
st.sidebar.markdown("[💼 LinkedIn](https://www.linkedin.com/in/karen-gomez-plazas/)")
st.sidebar.markdown("[🐙 GitHub](https://github.com/karengzplazas)")