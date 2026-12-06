import os

import pandas as pd
import requests
import streamlit as st

# =========================================================
# CONFIGURACIÓN GENERAL
# =========================================================

st.set_page_config(
    page_title="Enrolamiento TEMM IA",
    page_icon="🤖",
    layout="wide",
)


# =========================================================
# CONFIGURACIÓN DE LA API
# =========================================================

def obtener_api_url():
    """
    Determina la URL de Flask en este orden:

    1. Variable de entorno API_BASE_URL.
    2. Secreto de Streamlit Community Cloud.
    3. Flask local en http://localhost:5000.
    """

    api_entorno = os.getenv("API_BASE_URL")

    if api_entorno:
        return api_entorno.rstrip("/")

    try:
        api_secrets = st.secrets.get("API_BASE_URL")

        if api_secrets:
            return str(api_secrets).rstrip("/")

    except st.errors.StreamlitSecretNotFoundError:
        pass

    return "http://localhost:5000"


API = obtener_api_url()

# =========================================================
# ESTADO DE SESIÓN
# =========================================================

if "chat" not in st.session_state:
    st.session_state.chat = []

if "last_visual" not in st.session_state:
    st.session_state.last_visual = None


# =========================================================
# COMPROBACIÓN DE LA API
# =========================================================

def api_ok():
    try:
        respuesta = requests.get(
            API,
            timeout=3,
        )
        return respuesta.ok

    except requests.RequestException:
        return False


# =========================================================
# BARRA LATERAL
# =========================================================

with st.sidebar:
    st.header("Enrolamiento TEMM IA")

    if api_ok():
        st.success("API conectada")
    else:
        st.error("API no disponible")

    page = st.radio(
        "Navegación",
        [
            "Inicio",
            "Chatbot NLP",
            "Clasificador visual",
            "Agente híbrido",
            "Métricas",
            "Ética y privacidad",
        ],
    )

    st.caption(f"API: {API}")

    if st.button("Limpiar sesión"):
        st.session_state.clear()
        st.rerun()

# =========================================================
# PÁGINA DE INICIO
# =========================================================

if page == "Inicio":
    st.info(
        "Prototipo académico con datos sintéticos. "
        "No ingrese CURP, INE, DN ni imágenes reales."
    )

    st.markdown(
        "Integra **NLP**, **clasificación visual**, "
        "**agente híbrido**, **Flask** y **Streamlit**."
    )


# =========================================================
# CHATBOT NLP
# =========================================================

elif page == "Chatbot NLP":
    st.subheader("Chatbot de orientación sobre enrolamiento")

    st.write(
        "Escribe una consulta sobre enrolamiento, privacidad, "
        "ayuda, portal oficial o clasificación de imágenes."
    )

    # Mostrar las conversaciones guardadas.
    for mensaje in st.session_state.chat:
        with st.chat_message(mensaje["role"]):
            st.write(mensaje["content"])

            if mensaje.get("caption"):
                st.caption(mensaje["caption"])

    pregunta = st.chat_input(
        "Ejemplo: Quiero consultar el estado de enrolamiento de mi línea"
    )

    if pregunta:
        # Mostrar la pregunta sin forzar una recarga.
        with st.chat_message("user"):
            st.write(pregunta)

        try:
            respuesta_http = requests.post(
                f"{API}/chat",
                json={"mensaje": pregunta},
                timeout=15,
            )

            try:
                datos = respuesta_http.json()

            except requests.exceptions.JSONDecodeError:
                raise RuntimeError(
                    "La API respondió con un contenido que no es JSON."
                )

            if not respuesta_http.ok:
                raise RuntimeError(
                    datos.get(
                        "error",
                        "La API no pudo procesar la consulta.",
                    )
                )

            intencion = datos.get(
                "intencion",
                "no disponible",
            )

            confianza = float(
                datos.get(
                    "confianza",
                    0,
                )
            )

            latencia = datos.get(
                "latencia_segundos",
                "no disponible",
            )

            respuesta_agente = datos.get(
                "respuesta",
                "No se recibió una respuesta del agente.",
            )

            detalle = (
                f"Intención: {intencion} | "
                f"Confianza: {confianza:.1%} | "
                f"Latencia: {latencia} segundos"
            )

            # Guardar pregunta y respuesta.
            st.session_state.chat.append(
                {
                    "role": "user",
                    "content": pregunta,
                }
            )

            st.session_state.chat.append(
                {
                    "role": "assistant",
                    "content": respuesta_agente,
                    "caption": detalle,
                }
            )

            # Mostrar la respuesta sin st.rerun().
            with st.chat_message("assistant"):
                st.write(respuesta_agente)
                st.caption(detalle)

        except requests.exceptions.ConnectionError:
            st.error(
                "No fue posible conectar con Flask. "
                "Comprueba que la API continúe activa en "
                "http://localhost:5000."
            )

        except requests.exceptions.Timeout:
            st.error(
                "La API tardó más de 15 segundos en responder."
            )

        except Exception as error:
            st.error(
                f"No fue posible completar la consulta: {error}"
            )


# =========================================================
# CLASIFICADOR VISUAL
# =========================================================

elif page == "Clasificador visual":
    st.subheader("Clasificador de imágenes sintéticas")

    st.write(
        "Carga una imagen sintética de una de las categorías: "
        "gato claro, gato oscuro o gato atigrado."
    )

    archivo = st.file_uploader(
        "Imagen JPG, JPEG o PNG de máximo 5 MB",
        type=["jpg", "jpeg", "png"],
    )

    archivo_valido = False

    if archivo is not None:
        if archivo.size > 5 * 1024 * 1024:
            st.error(
                "La imagen supera el límite permitido de 5 MB."
            )

        else:
            archivo_valido = True

            st.image(
                archivo,
                caption=archivo.name,
                width=350,
            )

    if st.button(
            "Clasificar imagen",
            disabled=not archivo_valido,
    ):
        try:
            respuesta_http = requests.post(
                f"{API}/predict",
                files={
                    "file": (
                        archivo.name,
                        archivo.getvalue(),
                        archivo.type,
                    )
                },
                timeout=30,
            )

            try:
                datos = respuesta_http.json()

            except requests.exceptions.JSONDecodeError:
                raise RuntimeError(
                    "La respuesta del clasificador no es JSON."
                )

            if not respuesta_http.ok:
                raise RuntimeError(
                    datos.get(
                        "error",
                        "La API no pudo clasificar la imagen.",
                    )
                )

            st.session_state.last_visual = datos

        except requests.exceptions.ConnectionError:
            st.error(
                "La API Flask no está disponible."
            )

        except requests.exceptions.Timeout:
            st.error(
                "El clasificador tardó más de 30 segundos."
            )

        except Exception as error:
            st.error(
                f"No fue posible clasificar la imagen: {error}"
            )

    if st.session_state.last_visual:
        resultado = st.session_state.last_visual

        st.success(
            "Clasificación terminada correctamente."
        )

        columna_1, columna_2, columna_3 = st.columns(3)

        columna_1.metric(
            "Clase",
            resultado.get(
                "clase",
                "No disponible",
            ),
        )

        columna_2.metric(
            "Confianza",
            f"{float(resultado.get('confianza', 0)):.1%}",
        )

        columna_3.metric(
            "Latencia",
            f"{resultado.get('latencia_segundos', 0)} segundos",
        )

        probabilidades = resultado.get("probabilidades")

        if probabilidades:
            st.subheader("Probabilidades por clase")
            st.json(probabilidades)


# =========================================================
# AGENTE HÍBRIDO
# =========================================================

elif page == "Agente híbrido":
    st.subheader("Agente inteligente híbrido")

    st.write(
        "El agente combina la clasificación probabilística "
        "de intención con reglas de coordinación."
    )

    solicitud = st.text_input(
        "Escribe una solicitud para el agente",
        placeholder="Ejemplo: ¿Cómo protegen mis datos?",
    )

    if st.button("Ejecutar agente"):
        if not solicitud.strip():
            st.warning(
                "Escribe una solicitud antes de continuar."
            )

        else:
            try:
                respuesta_http = requests.post(
                    f"{API}/agent",
                    json={"mensaje": solicitud},
                    timeout=15,
                )

                datos = respuesta_http.json()

                if not respuesta_http.ok:
                    raise RuntimeError(
                        datos.get(
                            "error",
                            "No fue posible ejecutar el agente.",
                        )
                    )

                st.success(
                    "El agente procesó la solicitud."
                )

                st.write(
                    datos.get(
                        "respuesta",
                        "No se recibió una respuesta.",
                    )
                )

                st.caption(
                    f"Intención: "
                    f"{datos.get('intencion', 'no disponible')} | "
                    f"Confianza: "
                    f"{float(datos.get('confianza', 0)):.1%} | "
                    f"Latencia: "
                    f"{datos.get('latencia_segundos', 0)} segundos"
                )

                with st.expander("Ver respuesta JSON"):
                    st.json(datos)

            except requests.exceptions.ConnectionError:
                st.error(
                    "La API Flask no está disponible."
                )

            except requests.exceptions.Timeout:
                st.error(
                    "El agente tardó más de 15 segundos."
                )

            except Exception as error:
                st.error(
                    f"No fue posible ejecutar el agente: {error}"
                )


# =========================================================
# MÉTRICAS
# =========================================================

elif page == "Métricas":
    st.subheader("Métricas reproducibles del proyecto")

    try:
        metricas_nlp = pd.read_json(
            "metricas/nlp_metrics.json",
            typ="series",
        )

        metricas_vision = pd.read_json(
            "metricas/vision_metrics.json",
            typ="series",
        )

        columna_nlp, columna_vision = st.columns(2)

        with columna_nlp:
            st.markdown("### NLP")

            st.metric(
                "Accuracy",
                f"{float(metricas_nlp['accuracy']):.1%}",
            )

            st.metric(
                "Precisión ponderada",
                f"{float(metricas_nlp['precision_weighted']):.1%}",
            )

            st.metric(
                "Recall ponderado",
                f"{float(metricas_nlp['recall_weighted']):.1%}",
            )

            st.metric(
                "F1 ponderado",
                f"{float(metricas_nlp['f1_weighted']):.1%}",
            )

            st.dataframe(
                metricas_nlp.rename("Valor"),
                use_container_width=True,
            )

        with columna_vision:
            st.markdown("### Visión")

            st.metric(
                "Accuracy",
                f"{float(metricas_vision['accuracy']):.1%}",
            )

            st.metric(
                "Precisión ponderada",
                f"{float(metricas_vision['precision_weighted']):.1%}",
            )

            st.metric(
                "Recall ponderado",
                f"{float(metricas_vision['recall_weighted']):.1%}",
            )

            st.metric(
                "F1 ponderado",
                f"{float(metricas_vision['f1_weighted']):.1%}",
            )

            st.dataframe(
                metricas_vision.rename("Valor"),
                use_container_width=True,
            )

        st.warning(
            "Las métricas corresponden a datos sintéticos "
            "altamente separables. No representan desempeño "
            "con datos productivos."
        )

    except FileNotFoundError:
        st.error(
            "No se encontraron los archivos de métricas."
        )

        st.code(
            "python scripts/train_nlp.py\n"
            "python scripts/train_vision.py",
            language="powershell",
        )

    except Exception as error:
        st.error(
            f"No fue posible mostrar las métricas: {error}"
        )


# =========================================================
# ÉTICA Y PRIVACIDAD
# =========================================================

elif page == "Ética y privacidad":
    st.subheader("Uso responsable de la solución")

    st.warning(
        "No cargue CURP, INE, números telefónicos reales, "
        "rostros, documentos oficiales ni datos de clientes."
    )

    st.markdown(
        """
### Principios aplicados

- Uso exclusivo de datos sintéticos.
- Minimización de datos.
- Transparencia sobre intención y confianza.
- Supervisión humana de los resultados.
- Procesamiento de imágenes en memoria.
- Registros técnicos sin contenido sensible.
- Uso exclusivamente académico.
        """
    )

    st.info(
        "La aplicación es un prototipo educativo. "
        "No reemplaza validaciones oficiales de identidad "
        "ni decisiones regulatorias."
    )

# =========================================================
# PIE DE PÁGINA
# =========================================================

st.divider()

st.caption(
    "Proyecto Final MBIA2602 | "
    "Myriam Wong Ortega | "
    "Uso académico"
)
