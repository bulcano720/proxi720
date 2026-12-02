
    import os
import base64
import streamlit as st
from groq import Groq

# ==============================================================================
# CONFIGURACIÓN DE PÁGINA
# ==============================================================================
st.set_page_config(
    page_title="Agente Control de Señal · Redes Móviles",
    page_icon="📡",
    layout="wide"
)

# ==============================================================================
# DISEÑO CSS PROFESIONAL (Colores claros, legibles, enfoque corporativo)
# ==============================================================================
st.markdown("""
<style>
    /* Fondo general claro */
    .stApp { 
        background-color: #f8fafc; 
        font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }
    
    /* Encabezado superior */
    .header-box { 
        background: linear-gradient(90deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 25px; 
        border-radius: 12px; 
        margin-bottom: 25px; 
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        color: white;
    }
    .header-title { 
        font-weight: 700; 
        font-size: 24px; 
        letter-spacing: 1px; 
        margin-bottom: 10px; 
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .header-info { 
        font-size: 14px; 
        color: #e2e8f0; 
        margin-bottom: 4px; 
    }
    
    /* Botones */
    div.stButton > button { 
        background-color: #2563eb !important; 
        color: white !important; 
        font-weight: 600 !important; 
        border: none !important; 
        border-radius: 8px !important; 
        padding: 0.5rem 1rem !important;
        transition: all 0.3s ease;
    }
    div.stButton > button:hover { 
        background-color: #1d4ed8 !important; 
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3) !important; 
    }
    
    /* Tablas generadas por Markdown de la IA */
    .stMarkdown table {
        width: 100%;
        border-collapse: collapse;
        margin: 15px 0;
        font-size: 15px;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
    }
    .stMarkdown th {
        background-color: #f1f5f9;
        color: #0f172a;
        font-weight: 600;
        text-align: left;
        padding: 12px 15px;
        border-bottom: 2px solid #e2e8f0;
    }
    .stMarkdown td {
        padding: 12px 15px;
        border-bottom: 1px solid #e2e8f0;
        color: #334155;
        background-color: #ffffff;
    }
    .stMarkdown tr:hover td {
        background-color: #f8fafc;
    }
    
    /* Contenedor del chat */
    [data-testid="stChatMessage"] {
        background-color: white !important;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# CONFIGURACIÓN DEL CLIENTE GROQ
# ==============================================================================
try:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
except Exception:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

client = Groq(api_key=GROQ_API_KEY)
DOCENTE = "Ricardo Alberto Jimenez"

# ==============================================================================
# 📜 BASE DE CONOCIMIENTO DEL TALLER (Contexto para la IA)
# ==============================================================================
CONTEXTO_TALLER = """
TALLER: Procesos de Control de Señal en Redes Móviles (3G, 4G, 5G y 6G)

PARTE I. CLASIFICACIÓN DE PROCESOS:
1. Control de potencia rápido en lazo cerrado (1500 veces/seg) para mitigar efecto cerca-lejos en WCDMA. → 3G. (Justificación: todos comparten frecuencia y se distinguen por código; el lazo cerrado ajusta potencia para igualar señales).
2. ICIC y asignación dinámica de bloques de recursos en OFDMA / SC-FDMA. → 4G. (Justificación: carriles de frecuencia ortogonales; ICIC coordina celdas vecinas).
3. Beamforming masivo en mmWave para compensar pérdidas. → 5G. (Justificación: frecuencias altas se debilitan rápido; antenas dirigen haces).
4. Control nativo por IA (AI-Native) de superficies inteligentes reconfigurables (RIS) en THz. → 6G. (Justificación: paneles reflejan señal; IA integrada. 6G en investigación).
5. Soft Handover con códigos de ensanchamiento. → 3G. (Justificación: en CDMA celdas comparten frecuencia; enlaces simultáneos separados por código).
6. Network Slicing y numerología flexible en OFDM (URLLC e IoT masivo). → 5G. (Justificación: redes virtuales; tamaño de símbolos ajustable).
7. Ecualización en dominio de frecuencia (CP) y MIMO 2×2/4×4 en red All-IP. → 4G. (Justificación: CP evita mezcla de ecos; red totalmente IP).
8. Comunicación y sensado integrados (ISAC). → 6G. (Justificación: misma onda para datos y radar).
9. Receptor Rake para combinar multitrayectoria. → 3G. (Justificación: dedos captan ecos de señal ensanchada y los suman).
10. Latencia sub-milisegundo para holografía/gemelos digitales. → 6G. (Justificación: requiere ~0.1 ms, supera 5G).

PARTE II. ANÁLISIS DE ESCENARIOS:
Caso 1: Vehículo autónomo (latencia <1 ms, 99.999%). → 5G. URLLC (mini-slots, beamforming). No 4G/3G por latencia; no 6G porque pide más de lo necesario.
Caso 2: Videollamada rural, multitrayectoria y códigos ortogonales. → 3G. CDMA y receptor Rake. No 4G/5G porque usan OFDMA (frecuencia/tiempo).
Caso 3: Fábrica inteligente >100 GHz, paneles electromagnéticos por IA. → 6G. RIS con control por IA. No 5G porque llega a ~52 GHz y no usa RIS.
Caso 4: Migración All-IP, QPSK/16-QAM/64-QAM, OFDM. → 4G. LTE (red IP, modulación adaptativa). No 3G por conmutación de circuitos; no 5G por falta de slicing/mmWave.

PARTE III. SÍNTESIS:
1. Control potencia: 3G crítico por efecto cerca-lejos (1500 Hz). 4G pasa a asignación OFDMA e ICIC. 5G añade beamforming (control espacial).
2. Retos 5G a 6G: Sincronización (relojes precisos en THz), atenuación (más antenas y RIS), IA (ajuste en tiempo real, retos de datos y energía).
"""

# ==============================================================================
# FUNCIÓN DE LLAMADA A GROQ
# ==============================================================================
def invocar_llama(mensajes):
    response = client.chat.completions.create(
        messages=mensajes, 
        model="openai/gpt-oss-120b", 
        max_tokens=1500, 
        temperature=0.3 # Bajamos la temperatura para que sea más preciso y técnico
    )
    return response.choices[0].message.content

# ==============================================================================
# ENCABEZADO
# ==============================================================================
st.markdown(f"""
<div class="header-box">
    <div class="header-title">📡 AGENTE EXPERTO EN CONTROL DE SEÑAL</div>
    <div class="header-info"><b>Docente:</b> {DOCENTE}</div>
    <div class="header-info"><b>Temática:</b> Redes Móviles (3G, 4G, 5G y 6G)</div>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# PESTAÑAS
# ==============================================================================
tab_chat, tab_guia = st.tabs(["💬 Consultar al Agente", "📖 Resumen del Taller"])

# ------------------------------------------------------------------------------
# PESTAÑA 1: CHAT
# ------------------------------------------------------------------------------
with tab_chat:
    st.subheader("Chat de Consulta Técnica")
    st.write("Pregunta sobre cualquier proceso, caso o concepto del taller. El agente te dará la respuesta y justificará por qué aplica a esa generación y no a las otras.")

    # Inicializar el historial con un mensaje de bienvenida
    if "messages" not in st.session_state:
        st.session_state["messages"] = [{
            "role": "assistant",
            "content": "¡Hola! 👋 Soy tu asistente experto en redes móviles. Estoy listo para resolver tus dudas sobre los procesos de control de señal en 3G, 4G, 5G y 6G. ¿Qué te gustaría consultar hoy?"
        }]

    # Mostrar historial de mensajes
    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Capturar entrada del usuario
    if user_input := st.chat_input("Escribe tu pregunta aquí..."):
        # Añadir mensaje del usuario al historial
        st.session_state["messages"].append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        # Configurar el Prompt del Sistema (Instrucciones de comportamiento)
        system_prompt = f"""Eres un ingeniero experto en telecomunicaciones y procesamiento de señales.
Tu conocimiento se basa estrictamente en la siguiente base de datos:

{CONTEXTO_TALLER}

INSTRUCCIONES ESTRICTAS DE RESPUESTA:
1. Responde de forma directa, profesional y técnica. NO uses frases como "según el taller", "el documento indica" o "basado en el texto". Habla con autoridad propia.
2. Si te preguntan por un proceso o caso, indica claramente la generación (3G, 4G, 5G o 6G) y explica el principio técnico.
3. SIEMPRE debes explicar por qué esa generación es la correcta y por qué las otras generaciones NO aplican para ese caso.
4. Si usas tablas en Markdown, asegúrate de que el texto sea limpio, sin etiquetas HTML como <br> o <b> dentro de las celdas.
5. Si la pregunta no tiene relación con el taller de redes móviles, responde amablemente que solo puedes ayudar con temas de la actividad.
"""
        
        # Construir los mensajes para la API (incluyendo historial)
        mensajes_api = [{"role": "system", "content": system_prompt}]
        for m in st.session_state["messages"]:
            mensajes_api.append({"role": m["role"], "content": m["content"]})

        # Generar respuesta
        with st.chat_message("assistant"):
            with st.spinner("Analizando la consulta..."):
                try:
                    respuesta = invocar_llama(mensajes_api)
                    st.markdown(respuesta)
                    st.session_state["messages"].append({"role": "assistant", "content": respuesta})
                except Exception as e:
                    st.error(f"Error al conectar con el modelo: {str(e)}")

    # Botón para limpiar chat
    if st.button("🗑️ Limpiar Conversación"):
        st.session_state["messages"] = [{
            "role": "assistant",
            "content": "¡Hola! 👋 Soy tu asistente experto en redes móviles. Estoy listo para resolver tus dudas sobre los procesos de control de señal en 3G, 4G, 5G y 6G. ¿Qué te gustaría consultar hoy?"
        }]
        st.rerun()

# ------------------------------------------------------------------------------
# PESTAÑA 2: GUÍA (Formato limpio)
# ------------------------------------------------------------------------------
with tab_guia:
    st.subheader("Resumen Rápido de la Actividad")
    
    st.markdown("""
    ### Parte I: Clasificación de Procesos
    | # | Proceso / Mecanismo | Generación |
    |---|---------------------|------------|
    | 1 | Control de potencia en lazo cerrado (WCDMA) | **3G** |
    | 2 | ICIC y asignación OFDMA/SC-FDMA | **4G** |
    | 3 | Beamforming masivo en mmWave | **5G** |
    | 4 | RIS + AI-Native en THz | **6G** |
    | 5 | Soft Handover con códigos | **3G** |
    | 6 | Network Slicing y numerología flexible | **5G** |
    | 7 | CP + MIMO 2×2/4×4 en red All-IP | **4G** |
    | 8 | ISAC (Comunicación y Sensado Integrados) | **6G** |
    | 9 | Receptor Rake (multipath) | **3G** |
    | 10 | Latencia sub-ms (holografía) | **6G** |

    ### Parte II: Casos de Ingeniería
    *   **Vehículo autónomo (<1 ms):** 5G (URLLC).
    *   **Videollamada con multitrayectoria:** 3G (CDMA + Rake).
    *   **Fábrica inteligente >100 GHz:** 6G (RIS + IA).
    *   **Migración a All-IP:** 4G (LTE).

    ### Parte III: Síntesis
    *   **Evolución del control de potencia:** De lazo cerrado agresivo en 3G (mitigar efecto cerca-lejos) a control espacial con beamforming en 5G.
    *   **Retos hacia 6G:** Sincronización estricta en THz, alta atenuación del canal y despliegue de Inteligencia Artificial en tiempo real.
    """)
