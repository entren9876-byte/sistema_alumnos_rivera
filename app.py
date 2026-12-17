
# ==========================================================
# SISTEMA DE GESTION DE ALUMNOS
# Administración de Redes y Comunicaciones
# Python + Streamlit + Supabase
# ==========================================================

import os
import certifi

# Configuracion SSL
os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()
os.environ["CURL_CA_BUNDLE"] = certifi.where()

import streamlit as st
import pandas as pd
from supabase import create_client

from servicios import (
    listar_programas,
    crear_programa,
    listar_alumnos,
    crear_alumno,
    listar_cursos,
    crear_curso,
    registrar_matricula,
    listar_matriculas,
    listar_cursos_asignados,
    registrar_pago,
    listar_pagos
)

# ==========================================================
# CONFIGURACION DE PAGINA
# ==========================================================

st.set_page_config(
    page_title="Sistema de Gestión de Alumnos",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# DISEÑO MORADO CLARO
# ==========================================================

st.markdown("""
<style>

/* Fondo principal */
.stApp {
    background-color: #F7F3FC !important;
}

/* Texto general */
.stApp,
.stApp p,
.stApp label,
.stApp li {
    color: #302342;
}

/* Titulos */
h1, h2, h3, h4 {
    color: #542080 !important;
    font-weight: 700 !important;
}

/* Barra lateral */
[data-testid="stSidebar"] {
    background-color: #35145C !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div {
    color: white;
}

/* Separadores */
hr {
    border-color: #DCCBEF;
}

/* Formularios */
[data-testid="stForm"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCCBEF;
    border-radius: 12px;
    padding: 20px;
}

/* Campos de texto */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #302342 !important;
    border: 1px solid #B99BD8 !important;
    border-radius: 8px !important;
}

/* Listas desplegables */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #302342 !important;
    border-color: #B99BD8 !important;
}

/* Opciones de selección */
[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: white !important;
}

[data-baseweb="menu"] * {
    color: #302342 !important;
}

/* Botones */
.stButton button,
.stFormSubmitButton button {
    background-color: #7137A8 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600;
    padding: 8px 18px;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #512078 !important;
    color: white !important;
}

/* Paneles de métricas */
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E3D4F5;
    padding: 18px;
    border-radius: 12px;
}

/* Tablas */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 10px;
}

/* Expansores */
[data-testid="stExpander"] {
    background-color: white;
    border: 1px solid #DCCBEF;
    border-radius: 10px;
}

/* Mensajes */
[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# CONEXION SUPABASE
# ==========================================================

@st.cache_resource
def conectar_supabase():
    url = st.secrets["SUPABASE_URL"]
    clave = st.secrets["SUPABASE_KEY"]
    return create_client(url, clave)


try:
    supabase = conectar_supabase()
except Exception as error:
    st.error("No se pudo conectar con Supabase.")
    st.code(str(error))
    st.stop()


# ==========================================================
# FUNCIONES AUXILIARES
# ==========================================================

def mostrar_tabla(datos):
    if datos:
        df = pd.json_normalize(datos)
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Todavía no hay registros disponibles.")


def mostrar_error(error):
    st.error("Ocurrió un error al realizar la operación.")
    st.code(str(error))


# ==========================================================
# MENU LATERAL
# ==========================================================

st.sidebar.title("🎓 Sistema de Alumnos")
st.sidebar.markdown("---")

opcion = st.sidebar.radio(
    "MENÚ PRINCIPAL",
    [
        "Inicio",
        "Programas",
        "Alumnos",
        "Cursos",
        "Matrículas",
        "Cursos asignados",
        "Pagos"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Sistema de Gestión de Alumnos")
st.sidebar.caption("Administración de Redes y Comunicaciones")
st.sidebar.caption("Proyecto de Innovación Tecnológica - 2026")


# ==========================================================
# ENCABEZADO
# ==========================================================

st.title("🎓 Sistema de Gestión de Alumnos")
st.write("Administración de Redes y Comunicaciones")
st.divider()


# ==========================================================
# INICIO
# ==========================================================

if opcion == "Inicio":

    st.header("Panel principal")

    st.write(
        "Bienvenido al Sistema de Gestión de Alumnos."
    )

    try:
        programas = listar_programas(supabase)
        alumnos = listar_alumnos(supabase)
        cursos = listar_cursos(supabase)
        matriculas = listar_matriculas(supabase)
        pagos = listar_pagos(supabase)

        col1, col2, col3 = st.columns(3)

        col1.metric("📚 Programas", len(programas))
        col2.metric("👨‍🎓 Alumnos", len(alumnos))
        col3.metric("📖 Cursos", len(cursos))

        col4, col5 = st.columns(2)

        col4.metric("📝 Matrículas", len(matriculas))
        col5.metric("💰 Pagos", len(pagos))

        st.success("Conexión con Supabase realizada.")

    except Exception as error:
        mostrar_error(error)


# ==========================================================
# PROGRAMAS
# ==========================================================

elif opcion == "Programas":

    st.header("📚 Programas de estudio")

    with st.expander("➕ Registrar nuevo programa", expanded=True):

        with st.form("form_programa"):

            nombres = st.text_input("Nombre del programa")

            guardar = st.form_submit_button(
                "Registrar programa"
            )

            if guardar:
                if nombres.strip():
                    try:
                        crear_programa(
                            supabase,
                            nombres.strip()
                        )
                        st.success("Programa registrado correctamente.")
                        st.rerun()

                    except Exception as error:
                        mostrar_error(error)
                else:
                    st.warning("Escribe el nombre del programa.")

    st.subheader("Programas registrados")

    try:
        mostrar_tabla(listar_programas(supabase))
    except Exception as error:
        mostrar_error(error)


# ==========================================================
# ALUMNOS
# ==========================================================

elif opcion == "Alumnos":

    st.header("👨‍🎓 Registro de alumnos")

    try:
        programas = listar_programas(supabase)

        if not programas:
            st.warning("Primero registra un programa de estudios.")

        else:

            opciones_programas = {
                p["nombres"]: p["id_programa"]
                for p in programas
            }

            with st.expander(
                "➕ Registrar nuevo alumno",
                expanded=True
            ):

                with st.form("form_alumno"):

                    dni = st.text_input(
                        "DNI",
                        max_chars=8
                    )

                    nombres = st.text_input("Nombres")
                    apellidos = st.text_input("Apellidos")

                    ciclo = st.selectbox(
                        "Ciclo",
                        ["I", "II", "III", "IV", "V", "VI"]
                    )

                    telefono = st.text_input("Teléfono")
                    direccion = st.text_input("Dirección")

                    programa = st.selectbox(
                        "Programa de estudios",
                        list(opciones_programas.keys())
                    )

                    guardar = st.form_submit_button(
                        "Registrar alumno"
                    )

                    if guardar:

                        if not dni.isdigit() or len(dni) != 8:
                            st.warning(
                                "El DNI debe contener exactamente 8 números."
                            )

                        elif not nombres.strip() or not apellidos.strip():
                            st.warning(
                                "Completa los nombres y apellidos."
                            )

                        else:
                            try:
                                crear_alumno(
                                    supabase,
                                    dni,
                                    nombres.strip(),
                                    apellidos.strip(),
                                    ciclo,
                                    telefono.strip(),
                                    direccion.strip(),
                                    opciones_programas[programa]
                                )

                                st.success(
                                    "Alumno registrado correctamente."
                                )
                                st.rerun()

                            except Exception as error:
                                mostrar_error(error)

        st.subheader("Alumnos registrados")
        mostrar_tabla(listar_alumnos(supabase))

    except Exception as error:
        mostrar_error(error)


# ==========================================================
# CURSOS
# ==========================================================

elif opcion == "Cursos":

    st.header("📖 Gestión de cursos")

    try:
        programas = listar_programas(supabase)

        if not programas:
            st.warning("Primero registra un programa de estudios.")

        else:

            opciones_programas = {
                p["nombres"]: p["id_programa"]
                for p in programas
            }

            with st.expander(
                "➕ Registrar nuevo curso",
                expanded=True
            ):

                with st.form("form_curso"):

                    nombre = st.text_input("Nombre del curso")

                    ciclo = st.selectbox(
                        "Ciclo del curso",
                        ["I", "II", "III", "IV", "V", "VI"]
                    )

                    creditos = st.number_input(
                        "Créditos",
                        min_value=1,
                        max_value=20,
                        value=3
                    )

                    horas = st.number_input(
                        "Horas semanales",
                        min_value=1,
                        max_value=40,
                        value=4
                    )

                    programa = st.selectbox(
                        "Programa de estudios",
                        list(opciones_programas.keys())
                    )

                    guardar = st.form_submit_button(
                        "Registrar curso"
                    )

                    if guardar:

                        if nombre.strip():
                            try:
                                crear_curso(
                                    supabase,
                                    nombre.strip(),
                                    ciclo,
                                    creditos,
                                    horas,
                                    opciones_programas[programa]
                                )

                                st.success("Curso registrado correctamente.")
                                st.rerun()

                            except Exception as error:
                                mostrar_error(error)

                        else:
                            st.warning("Escribe el nombre del curso.")

        st.subheader("Cursos registrados")
        mostrar_tabla(listar_cursos(supabase))

    except Exception as error:
        mostrar_error(error)


# ==========================================================
# MATRICULAS
# ==========================================================

elif opcion == "Matrículas":

    st.header("📝 Matrícula de alumnos")

    try:
        alumnos = listar_alumnos(supabase)

        if not alumnos:
            st.warning("Primero registra alumnos.")

        else:

            opciones_alumnos = {
                f'{a["dni"]} - {a["nombres"]} {a["apellidos"]}':
                a["id_alumno"]
                for a in alumnos
            }

            with st.expander(
                "➕ Registrar matrícula",
                expanded=True
            ):

                with st.form("form_matricula"):

                    alumno = st.selectbox(
                        "Seleccionar alumno",
                        list(opciones_alumnos.keys())
                    )

                    periodo = st.selectbox(
                        "Periodo académico",
                        ["2026-I", "2026-II", "2027-I"]
                    )

                    guardar = st.form_submit_button(
                        "Matricular alumno"
                    )

                    if guardar:
                        try:
                            resultado = registrar_matricula(
                                supabase,
                                opciones_alumnos[alumno],
                                periodo
                            )

                            st.success(
                                "Matrícula procesada correctamente."
                            )

                            st.write("Resultado de la matrícula:")
                            st.json(resultado)

                            st.rerun()

                        except Exception as error:
                            mostrar_error(error)

        st.subheader("Matrículas registradas")
        mostrar_tabla(listar_matriculas(supabase))

    except Exception as error:
        mostrar_error(error)


# ==========================================================
# CURSOS ASIGNADOS
# ==========================================================

elif opcion == "Cursos asignados":

    st.header("📋 Cursos asignados a los alumnos")

    try:
        cursos_asignados = listar_cursos_asignados(supabase)

        mostrar_tabla(cursos_asignados)

    except Exception as error:
        mostrar_error(error)


# ==========================================================
# PAGOS
# ==========================================================

elif opcion == "Pagos":

    st.header("💰 Registro de pagos")

    try:
        matriculas = listar_matriculas(supabase)

        if not matriculas:
            st.warning("Primero registra una matrícula.")

        else:

            opciones_matriculas = {}

            for matricula in matriculas:

                alumno = matricula.get("alumno") or {}

                nombre = (
                    f'Matrícula {matricula["id_matricula"]} - '
                    f'{alumno.get("nombres", "")} '
                    f'{alumno.get("apellidos", "")}'
                )

                opciones_matriculas[nombre] = (
                    matricula["id_matricula"]
                )

            with st.expander(
                "➕ Registrar nuevo pago",
                expanded=True
            ):

                with st.form("form_pago"):

                    matricula = st.selectbox(
                        "Seleccionar matrícula",
                        list(opciones_matriculas.keys())
                    )

                    fecha_pago = st.date_input(
                        "Fecha de pago"
                    )

                    monto = st.number_input(
                        "Monto (S/)",
                        min_value=0.01,
                        value=100.00,
                        step=10.00
                    )

                    metodo = st.selectbox(
                        "Método de pago",
                        [
                            "Efectivo",
                            "Transferencia",
                            "Depósito",
                            "Otro"
                        ]
                    )

                    observacion = st.text_input(
                        "Observación"
                    )

                    guardar = st.form_submit_button(
                        "Registrar pago"
                    )

                    if guardar:
                        try:
                            registrar_pago(
                                supabase,
                                opciones_matriculas[matricula],
                                fecha_pago.isoformat(),
                                monto,
                                metodo,
                                observacion
                            )

                            st.success("Pago registrado correctamente.")
                            st.rerun()

                        except Exception as error:
                            mostrar_error(error)

        st.subheader("Pagos registrados")
        mostrar_tabla(listar_pagos(supabase))

    except Exception as error:
        mostrar_error(error)


# ==========================================================
# FIN DEL SISTEMA
# ==========================================================
