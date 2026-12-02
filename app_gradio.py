import os
import base64
import streamlit as st
import streamlit.components.v1 as components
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
# DISEÑO CSS FUTURISTA / HUD (Cian y Azul Neón) - REUTILIZADO
# ==============================================================================
st.markdown("""
<style>
    [data-testid="stChatMessageAvatarAssistant"] { display: none !important; }
    .stApp { background-color: #030814; color: #00f0ff; font-family: 'Consolas', monospace; }
    .header-box { background: linear-gradient(135deg, rgba(0, 240, 255, 0.05) 0%, rgba(0, 100, 255, 0.15) 100%); border: 1px solid #00f0ff; box-shadow: 0 0 20px rgba(0, 240, 255, 0.4); padding: 25px; border-radius: 10px; margin-bottom: 25px; position: relative; overflow: hidden; }
    .header-title { color: #00f0ff; text-shadow: 0 0 12px #00f0ff; font-weight: bold; font-size: 26px; letter-spacing: 3px; margin-bottom: 15px; }
    .header-info { color: #8ae3ff; font-size: 14px; margin-bottom: 6px; text-transform: uppercase; }
    div.stButton > button { background: linear-gradient(90deg, #001f3f, #0055ff) !important; color: #00f0ff !important; font-weight: bold !important; border: 1px solid #00f0ff !important; border-radius: 4px !important; }
    div.stButton > button:hover { background: linear-gradient(90deg, #0055ff, #00c3ff) !important; color: #ffffff !important; box-shadow: 0 0 20px #00f0ff !important; }
    .stTextInput input, .stTextArea textarea, .stSelectbox, .stSlider { background-color: #061224 !important; color: #00f0ff !important; border: 1px solid #0088ff !important; }
    .plan-card { background: rgba(0, 240, 255, 0.05); border: 1px solid #00f0ff; border-radius: 8px; padding: 20px; text-align: center; box-shadow: 0 0 15px rgba(0, 240, 255, 0.2); margin-bottom: 15px; }
    .plan-title { font-size: 20px; font-weight: bold; color: #00f0ff; margin-bottom: 10px; }
    .plan-price { font-size: 28px; color: #ffffff; text-shadow: 0 0 10px #00f0ff; margin-bottom: 15px; }
    .plan-features { color: #8ae3ff; font-size: 14px; text-align: left; margin-bottom: 15px; }
    .stApp::before { content: ""; position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: 0; pointer-events: none; opacity: 0.10; background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='600' height='600' viewBox='0 0 600 600'><g fill='none' stroke='%2300f0ff' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'><path d='M60 100 L60 140 M45 115 L75 115 M50 100 L70 100 M55 85 L65 85'/><rect x='45' y='140' width='30' height='40' rx='4'/><circle cx='60' cy='155' r='3'/><circle cx='60' cy='170' r='3'/><path d='M130 90 q20 -20 40 0 M140 100 q10 -10 20 0 M150 110 v15 M140 125 h20'/><rect x='135' y='130' width='30' height='45' rx='4'/><rect x='145' y='140' width='10' height='25' rx='2'/><circle cx='230' cy='120' r='15'/><path d='M230 105 L230 135 M215 120 L245 120'/><circle cx='230' cy='120' r='5'/><path d='M215 120 A15 15 0 0 1 245 120'/><circle cx='320' cy='100' r='18'/><path d='M320 82 L320 118 M302 100 L338 100'/><circle cx='320' cy='100' r='6'/><path d='M320 118 L320 140 M320 82 L320 60'/><path d='M302 82 L285 65 M338 82 L355 65'/><rect x='400' y='80' width='40' height='40' rx='5'/><circle cx='420' cy='100' r='4'/><circle cx='420' cy='100' r='8'/><circle cx='420' cy='100' r='12'/><path d='M420 112 L420 120 M412 120 L428 120'/><path d='M500 80 L520 60 L540 80 L520 100 Z'/><circle cx='520' cy='80' r='8'/><circle cx='520' cy='80' r='4'/><circle cx='60' cy='250' r='15'/><circle cx='60' cy='250' r='25'/><circle cx='60' cy='250' r='35'/><circle cx='60' cy='250' r='45'/><circle cx='60' cy='250' r='55'/><path d='M25 250 L15 250 M95 250 L105 250 M60 215 L60 205 M60 285 L60 295'/><rect x='150' y='240' width='30' height='40' rx='4'/><path d='M160 250 L170 250 M160 260 L170 260 M160 270 L165 270'/><circle cx='200' cy='260' r='20'/><path d='M190 260 L210 260 M200 250 L200 270'/><path d='M200 280 L200 295 M180 295 L220 295'/><path d='M280 220 L300 240 L280 260 L260 240 Z'/><circle cx='280' cy='240' r='5'/><rect x='340' y='230' width='50' height='30' rx='4'/><path d='M350 230 L350 245 M360 230 L360 245 M370 230 L370 245'/><rect x='420' y='225' width='40' height='50' rx='4'/><circle cx='440' cy='240' r='3'/><circle cx='440' cy='255' r='3'/><circle cx='440' cy='270' r='3'/><path d='M480 230 Q500 210 520 230'/><path d='M490 240 Q500 230 510 240'/><path d='M500 250 Q500 245 500 250'/><circle cx='500' cy='255' r='2'/><circle cx='60' cy='400' r='20'/><path d='M50 400 L70 400 M60 390 L60 410'/><path d='M60 380 L60 370 M60 420 L60 430'/><path d='M40 380 L50 370 M80 380 L70 370'/><path d='M40 420 L50 430 M80 420 L70 430'/><rect x='120' y='380' width='40' height='40' rx='5'/><path d='M125 385 L155 385'/><path d='M130 390 L150 390'/><path d='M140 390 L140 410 M130 410 L150 410'/><circle cx='200' cy='400' r='15'/><path d='M185 400 L215 400 M200 385 L200 415'/><path d='M200 415 L200 430'/><rect x='190' y='430' width='20' height='10' rx='2'/><path d='M260 390 Q280 360 300 390 Q320 420 340 390'/><path d='M280 390 L280 420'/><path d='M300 390 L300 420'/><path d='M320 390 L320 420'/><path d='M280 420 L320 420'/><path d='M280 420 L270 430'/><path d='M320 420 L330 430'/><rect x='360' y='380' width='40' height='40' rx='4'/><path d='M370 380 L370 390 M380 380 L380 390'/><circle cx='370' cy='400' r='3'/><circle cx='385' cy='400' r='3'/><circle cx='370' cy='410' r='3'/><circle cx='385' cy='410' r='3'/><circle cx='450' cy='400' r='25'/><path d='M450 375 L450 400'/><path d='M450 400 L430 420'/><path d='M450 400 L470 420'/><circle cx='450' cy='400' r='5'/><path d='M520 380 L530 370 L540 380 L530 390 Z'/><circle cx='530' cy='380' r='4'/><path d='M500 400 L520 400 M540 400 L560 400'/><rect x='50' y='520' width='40' height='30' rx='4'/><path d='M55 525 L85 525'/><path d='M60 530 L80 530'/><path d='M70 530 L70 545'/><path d='M130 520 L150 520 L150 550 L130 550 Z'/><circle cx='140' cy='535' r='3'/><path d='M210 520 L230 520 L230 550 L210 550 Z'/><circle cx='220' cy='535' r='3'/><circle cx='290' cy='535' r='15'/><path d='M275 535 L305 535 M290 520 L290 550'/><rect x='350' y='520' width='40' height='30' rx='4'/><circle cx='370' cy='535' r='4'/><path d='M430 530 Q450 510 470 530 Q490 550 510 530'/><path d='M440 540 Q460 520 480 540'/><path d='M460 550 Q470 540 480 550'/></g></svg>"); background-size: 500px 500px; background-repeat: repeat; }
    .stApp > * { position: relative; z-index: 1; }
    .header-box, [data-testid="stChatMessage"] { background: rgba(3, 8, 20, 0.85) !important; backdrop-filter: blur(4px); position: relative; z-index: 2; }

    @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    @keyframes pulse { 0% { box-shadow: 0 0 10px #00f0ff, inset 0 0 10px #00f0ff; } 50% { box-shadow: 0 0 30px #0055ff, inset 0 0 20px #0055ff; } 100% { box-shadow: 0 0 10px #00f0ff, inset 0 0 10px #00f0ff; } }
    .cyber-core { width: 60px; height: 60px; border-radius: 50%; border: 3px dashed #00f0ff; background: radial-gradient(circle, rgba(0,240,255,0.2) 0%, transparent 70%); animation: spin 4s linear infinite, pulse 2s ease-in-out infinite; margin: 10px auto; position: relative; }
    .cyber-core::after { content: ""; position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 20px; height: 20px; background: #00f0ff; border-radius: 50%; box-shadow: 0 0 15px #00f0ff; }
    .cyber-core-chat { width: 40px; height: 40px; border-radius: 50%; border: 2px dashed #00f0ff; background: radial-gradient(circle, rgba(0,240,255,0.2) 0%, transparent 70%); animation: spin 4s linear infinite, pulse 2s ease-in-out infinite; position: relative; display: inline-block; }
    .cyber-core-chat::after { content: ""; position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 12px; height: 12px; background: #00f0ff; border-radius: 50%; box-shadow: 0 0 10px #00f0ff; }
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
CLAVE_ADMIN = "admin123"

# ==============================================================================
# 📜 BASE DE CONOCIMIENTO DEL TALLER (extraída del PDF)
# ==============================================================================
CONTEXTO_TALLER = """
TALLER: Procesos de Control de Señal en Redes Móviles (3G, 4G, 5G y 6G)

PARTE I. CLASIFICACIÓN DE PROCESOS DE CONTROL DE SEÑAL:
1. Control de potencia rápido en lazo cerrado (hasta 1500 veces por segundo) para mitigar el efecto cerca-lejos en canales con acceso WCDMA. → 3G. Justificación: En WCDMA todos los usuarios comparten la misma frecuencia y se distinguen por un código. Quien está cerca de la antena "tapa" a los lejanos (efecto cerca-lejos), así que la red ajusta la potencia de cada celular 1500 veces por segundo (lazo cerrado: mide y corrige sin parar) para que todos lleguen con fuerza similar.
2. Gestión de interferencia intercelda (ICIC) y asignación dinámica de bloques de recursos en subportadoras ortogonales (OFDMA / SC-FDMA). → 4G. Justificación: LTE reparte a los usuarios en "carriles" de frecuencia que no se estorban entre sí (subportadoras ortogonales). ICIC coordina con las celdas vecinas qué carriles usar, para no interferirse en los bordes de la celda.
3. Formación de haces adaptativa (Beamforming masivo) en bandas de ondas milimétricas (mmWave) para compensar altas pérdidas de propagación. → 5G. Justificación: En frecuencias muy altas (mmWave) la señal se debilita rápido. Muchas antenas pequeñas trabajan juntas y dirigen la señal como un "rayo" hacia cada usuario (beamforming), compensando esa pérdida.
4. Control nativo por Inteligencia Artificial (AI-Native) de superficies inteligentes reconfigurables (RIS) en bandas de Terahercios (THz). → 6G. Justificación: Las RIS son paneles que reflejan y reorientan la señal. En THz (frecuencias aún más altas que mmWave) las controla una IA integrada desde el diseño de la red. Es propio de 6G, que aún está en investigación.
5. Traspaso suave (Soft Handover) donde el terminal mantiene enlaces simultáneos con dos o más estaciones base usando códigos de ensanchamiento. → 3G. Justificación: Como en CDMA todas las celdas usan la misma frecuencia, el celular se conecta a varias antenas a la vez y separa cada enlace por su código. Así no se corta la llamada al pasar de una celda a otra.
6. Segmentación de red (Network Slicing) y numerología flexible en OFDM para atender simultáneamente tráfico de baja latencia (URLLC) e IoT masivo. → 5G. Justificación: Network slicing divide la red en "redes virtuales" según la necesidad (respuesta rápida o miles de sensores). La numerología flexible ajusta el tamaño de los símbolos OFDM para cada servicio. Ambas son novedades de 5G.
7. Ecualización en el dominio de la frecuencia asistida por prefijo cíclico (CP) y antenas MIMO estándar (2×2 o 4×4) en una red totalmente IP. → 4G. Justificación: El prefijo cíclico (CP) es un "colchón" que evita que los ecos de la señal se mezclen y facilita corregir el canal. MIMO 2×2 o 4×4 (varias antenas) y una red donde voz y datos viajan como paquetes IP son típicos de LTE.
8. Comunicación y sensado integrados (ISAC) que utilizan la misma forma de onda para transmitir datos y mapear el entorno físico con precisión milimétrica. → 6G. Justificación: Con ISAC la misma señal sirve para comunicar y, al rebotar en los objetos, también como radar para "ver" el entorno con gran detalle. Es una capacidad propia de 6G.
9. Receptor Rake (Rake Receiver) para combinar constructivamente múltiples trayectorias (multipath) de una señal de espectro ensanchado. → 3G. Justificación: El Rake tiene varios "dedos"; cada uno capta un eco de la señal (trayectoria) y luego los suma para reforzarla. Funciona porque la señal está ensanchada con un código (espectro ensanchado), típico de 3G.
10. Control de acceso y conmutación con latencia sub-milisegundo orientado a comunicaciones holográficas y gemelos digitales en tiempo real. → 6G. Justificación: Una demora (latencia) menor a 1 ms, cercana a 0,1 ms, supera lo que ofrece 5G (≈1 ms). Se necesita para holografía y gemelos digitales (copias virtuales de objetos reales).

PARTE II. ANÁLISIS DE ESCENARIOS DE INGENIERÍA:
Caso 1: Un vehículo autónomo requiere recibir alertas de frenado de emergencia con una latencia inferior a 1 ms y una confiabilidad del 99.999 %, manteniendo la estabilidad de la señal a alta velocidad en un entorno urbano denso. → Generación: 5G. Proceso: URLLC de 5G (comunicación ultra confiable y de baja demora): usa transmisiones muy cortas (mini-slots) y beamforming para llegar en 1 ms o menos con 99.999 % de éxito, incluso en movimiento. Por qué no las otras: 4G tarda decenas de milisegundos y 3G aún más. 6G (≈0,1 ms) sería más de lo que el caso pide.
Caso 2: Un usuario realiza una videollamada en movimiento dentro de una zona rural. La señal experimenta desvanecimiento por multitrayectoria y varios usuarios comparten la misma banda de frecuencia simultáneamente mediante códigos ortogonales. → Generación: 3G. Proceso: CDMA (los usuarios comparten la banda y se separan por códigos) y receptor Rake, que suma los ecos de la señal (multitrayectoria) para reforzarla en vez de perderla. Por qué no las otras: 4G y 5G separan a los usuarios por frecuencia y tiempo (OFDMA), no por códigos. 6G se centra en THz y RIS.
Caso 3: En una fábrica inteligente del futuro, se despliegan enlaces inalámbricos en frecuencias superiores a 100 GHz que rebotan dinámicamente en paneles electromagnéticos controlados por algoritmos de aprendizaje automático para esquivar obstáculos. → Generación: 6G. Proceso: RIS con control por IA: paneles que reflejan y redirigen la señal, guiados por aprendizaje automático, para rodear obstáculos en frecuencias sub-THz/THz (más de 100 GHz). Por qué no las otras: 5G llega solo hasta unos 52 GHz y no usa paneles reflectores inteligentes. 3G y 4G trabajan en frecuencias mucho más bajas.
Caso 4: Un operador móvil migra su red de voz y datos a una arquitectura puramente de conmutación de paquetes (All-IP), utilizando modulación adaptativa (QPSK, 16-QAM, 64-QAM) y multiplexación por división de frecuencias ortogonales. → Generación: 4G. Proceso: LTE: red totalmente IP (voz y datos como paquetes), OFDM (frecuencias que no se estorban) y modulación adaptativa (cambia entre QPSK, 16-QAM y 64-QAM según la calidad de la señal). Por qué no las otras: 3G aún usaba conmutación de circuitos para la voz y CDMA. 5G añade rasgos que el caso no menciona (slicing, mmWave, numerología flexible).

PARTE III. PREGUNTAS DE SÍNTESIS:
1. ¿Por qué el control de potencia en lazo cerrado era crítico en 3G (WCDMA) y cómo cambia el enfoque de control de señal al pasar a 4G (OFDMA) y 5G (MIMO masivo)?
3G: todos usan la misma frecuencia y se distinguen por código. La señal más fuerte tapa a las demás (efecto cerca-lejos), por eso la red ajusta la potencia de cada celular 1500 veces por segundo (lazo cerrado: mide y corrige constantemente).
4G (OFDMA): cada usuario recibe "carriles" de frecuencia separados que no se estorban. El control pasa a repartir bien esos recursos (carriles, tiempo, modulación) y a coordinar celdas vecinas (ICIC).
5G (MIMO masivo): muchas antenas dirigen la señal hacia cada usuario (beamforming). Se controla la dirección de la señal y no solo su potencia.
2. ¿Qué retos de procesamiento de señales introduce la transición de 5G a 6G en términos de sincronización, atenuación del canal y uso de inteligencia artificial?
Sincronización: en THz los relojes deben ser muy precisos (poco ruido de fase) y hay que alinear haces muy estrechos y paneles RIS.
Atenuación del canal: a mayor frecuencia la señal se debilita más (el aire la absorbe) y casi cualquier obstáculo la bloquea. Hacen falta más antenas, RIS y rutas alternativas.
Inteligencia artificial: debe ajustar haces, RIS y recursos en tiempo real, casi sin demora. Los retos son los datos de entrenamiento, el consumo de energía y poder explicar sus decisiones. Varios valores de 6G aún son visión de investigación, no estándar cerrado.
"""

# ==============================================================================
# 🎬 VIDEO DE BIENVENIDA (opcional, se mantiene la función)
# ==============================================================================
RUTA_VIDEO = "assets/bienvenida.mp4"

@st.cache_data(show_spinner=False)
def cargar_video_base64(ruta):
    try:
        with open(ruta, "rb") as f:
            return base64.b64encode(f.read()).decode()
    except (FileNotFoundError, OSError):
        return None

def mostrar_hero_bienvenida():
    video_b64 = cargar_video_base64(RUTA_VIDEO)
    if not video_b64: return
    video_html = f"""
    <div style="position: relative; width: 100%; height: 300px; overflow: hidden; border-radius: 10px; margin-bottom: 25px; border: 1px solid #00f0ff; box-shadow: 0 0 20px rgba(0, 240, 255, 0.3);">
        <video autoplay muted loop playsinline style="width: 100%; height: 100%; object-fit: cover;">
            <source src="data:video/mp4;base64,{video_b64}" type="video/mp4">
        </video>
        <div style="position: absolute; inset: 0; background: linear-gradient(135deg, rgba(3, 8, 20, 0.7) 0%, rgba(0, 85, 255, 0.4) 100%);"></div>
        <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); text-align: center; color: #00f0ff; text-shadow: 0 0 15px #00f0ff; font-family: 'Consolas', monospace;">
            <h1 style="font-size: 2.5rem; margin: 0; color: #ffffff;">CONEXIÓN ESTABLECIDA</h1>
            <p style="font-size: 1.1rem; margin: 0; letter-spacing: 2px;">AGENTE CONTROL DE SEÑAL</p>
        </div>
    </div>
    """
    st.markdown(video_html, unsafe_allow_html=True)

def invocar_llama(mensajes):
    response = client.chat.completions.create(
        messages=mensajes, model="openai/gpt-oss-120b", max_tokens=1200, temperature=0.5
    )
    return response.choices[0].message.content

# Mostrar video solo la primera vez
if "video_mostrado" not in st.session_state:
    mostrar_hero_bienvenida()
    st.session_state["video_mostrado"] = True
else:
    col_v1, col_v2 = st.columns([4, 1])
    with col_v2:
        if st.button("🎬 Ver video"):
            st.session_state.pop("video_mostrado", None)
            st.rerun()

# ==============================================================================
# ENCABEZADO (título cambiado, sin integrantes)
# ==============================================================================
st.markdown(f"""
<div class="header-box">
    <div class="header-title">📡 AGENTE CONTROL DE SEÑAL · REDES MÓVILES</div>
    <div class="header-info"><b>👨‍🏫 DOCENTE:</b> {DOCENTE}</div>
    <div class="header-info"><b>📚 TALLER:</b> Procesos de Control de Señal en Redes Móviles (3G, 4G, 5G y 6G)</div>
</div>
""", unsafe_allow_html=True)

# ==============================================================================
# PESTAÑAS PRINCIPALES
# ==============================================================================
tab_chat, tab_guia = st.tabs(["💬 Chat con el Agente", "📖 Guía del Taller"])

# ------------------------------------------------------------------------------
# PESTAÑA 1: CHAT
# ------------------------------------------------------------------------------
with tab_chat:
    st.subheader("📡 Terminal de Consulta Técnica")

    col_avatar, col_info = st.columns([1, 5])
    with col_avatar:
        st.markdown('<div class="cyber-core"></div>', unsafe_allow_html=True)
    with col_info:
        st.markdown("**SISTEMA ACTIVO:** `Agente de Control de Señal`")
        st.markdown("Pregunta sobre cualquier proceso del taller: clasificación, casos o síntesis.")

    st.divider()

    if "messages" not in st.session_state:
        st.session_state["messages"] = [{
            "role": "assistant",
            "content": "¡Hola! 👋 Soy el **Agente de Control de Señal**. Estoy entrenado con el taller de **Procesos de Control de Señal en Redes Móviles (3G, 4G, 5G y 6G)**. Puedes preguntarme por cualquier proceso, caso o pregunta de síntesis. Te responderé con la información del documento, explicando por qué esa generación y no las otras. ¿Qué deseas consultar?"
        }]

    # Mostrar historial
    for msg in st.session_state["messages"]:
        if msg["role"] == "assistant":
            with st.chat_message("assistant", avatar=None):
                col_icono, col_texto = st.columns([1, 15])
                with col_icono:
                    st.markdown('<div class="cyber-core-chat"></div>', unsafe_allow_html=True)
                with col_texto:
                    st.markdown(msg["content"])
        else:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

    # Capturar mensaje del usuario
    if user_input := st.chat_input("Escribe tu pregunta sobre el taller..."):
        st.session_state["messages"].append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)

        system_prompt = f"""Eres un ingeniero experto en procesamiento de señales y redes móviles (3G, 4G, 5G y 6G).
Tu única tarea es responder preguntas basándote EXCLUSIVAMENTE en la información del siguiente taller:

{CONTEXTO_TALLER}

REGLAS:
1. Responde solo lo que se te pregunta, con la información del taller.
2. Explica por qué esa generación es la correcta y por qué NO las otras (citando limitaciones de las otras tecnologías).
3. Si la pregunta es sobre un proceso de la Parte I, indica el número, la generación y la justificación técnica del documento.
4. Si la pregunta es sobre un caso de la Parte II, indica la generación, el proceso que lo resuelve y por qué no las otras.
5. Si la pregunta es sobre la Parte III, responde con la síntesis del documento.
6. Si la pregunta no está relacionada con el taller, indica amablemente que solo puedes responder sobre el taller de Control de Señal.
7. Usa un tono claro, técnico y respetuoso. Puedes usar tablas o listas para organizar la información.
8. No inventes información que no esté en el taller."""

        mensajes_api = [{"role": "system", "content": system_prompt}]
        for m in st.session_state["messages"]:
            mensajes_api.append({"role": m["role"], "content": m["content"]})

        with st.chat_message("assistant", avatar=None):
            col_icono2, col_texto2 = st.columns([1, 15])
            with col_icono2:
                st.markdown('<div class="cyber-core-chat"></div>', unsafe_allow_html=True)
            with col_texto2:
                with st.spinner("El núcleo está procesando..."):
                    try:
                        respuesta = invocar_llama(mensajes_api)
                        st.markdown(respuesta)
                        st.session_state["messages"].append({"role": "assistant", "content": respuesta})
                    except Exception as e:
                        st.error(f"❌ Error en respuesta del agente: {str(e)}")

    if st.button("🗑️ Limpiar Historial", key="btn_limpiar_chat"):
        st.session_state["messages"] = [{
            "role": "assistant",
            "content": "¡Hola! 👋 Soy el **Agente de Control de Señal**. Estoy entrenado con el taller de **Procesos de Control de Señal en Redes Móviles (3G, 4G, 5G y 6G)**. Puedes preguntarme por cualquier proceso, caso o pregunta de síntesis. Te responderé con la información del documento, explicando por qué esa generación y no las otras. ¿Qué deseas consultar?"
        }]
        st.rerun()

# ------------------------------------------------------------------------------
# PESTAÑA 2: GUÍA DEL TALLER (referencia rápida)
# ------------------------------------------------------------------------------
with tab_guia:
    st.subheader("📖 Guía rápida del taller")
    st.markdown("""
    ### Parte I — Clasificación de procesos
    | # | Proceso | Generación |
    |---|---------|------------|
    | 1 | Control de potencia en lazo cerrado (1500 Hz, WCDMA) | 3G |
    | 2 | ICIC + OFDMA/SC-FDMA | 4G |
    | 3 | Beamforming masivo en mmWave | 5G |
    | 4 | RIS + AI-Native en THz | 6G |
    | 5 | Soft Handover con códigos | 3G |
    | 6 | Network Slicing + numerología flexible | 5G |
    | 7 | CP + MIMO 2×2/4×4 + All-IP | 4G |
    | 8 | ISAC | 6G |
    | 9 | Receptor Rake | 3G |
    | 10 | Latencia sub-ms para holografía | 6G |

    ### Parte II — Casos
    | Caso | Generación | Proceso |
    |------|------------|---------|
    | 1. Vehículo autónomo (<1 ms, 99.999%) | 5G | URLLC |
    | 2. Videollamada rural con multitrayectoria y códigos | 3G | CDMA + Rake |
    | 3. Fábrica >100 GHz con paneles IA | 6G | RIS + IA |
    | 4. Migración All-IP con QAM adaptativa y OFDM | 4G | LTE |

    ### Parte III — Síntesis
    - **Control de potencia:** 3G crítico por efecto cerca-lejos (lazo cerrado 1500 Hz); 4G pasa a asignación de recursos OFDMA + ICIC; 5G añade beamforming (control espacial).
    - **Retos 5G→6G:** sincronización fina en THz, atenuación alta (más antenas/RIS), IA en tiempo real con retos de datos, energía y explicabilidad.
    """)
    st.info("💡 Usa la pestaña **Chat** para preguntar en lenguaje natural. El agente responderá con base en este taller.")