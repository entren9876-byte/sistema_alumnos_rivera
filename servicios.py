
# ==========================================
# SERVICIOS DEL SISTEMA DE GESTIÓN DE ALUMNOS
# Conexión con Supabase
# ==========================================


# ------------------------------------------
# PROGRAMAS DE ESTUDIO
# ------------------------------------------

def listar_programas(supabase):
    respuesta = (
        supabase.table("programa_estudios")
        .select("*")
        .order("id_programa")
        .execute()
    )
    return respuesta.data or []


def crear_programa(supabase, nombres):
    datos = {
        "nombres": nombres
    }

    respuesta = (
        supabase.table("programa_estudios")
        .insert(datos)
        .execute()
    )
    return respuesta.data


# Alias para compatibilidad con versiones anteriores
def registrar_programa(supabase, nombres):
    return crear_programa(supabase, nombres)


# ------------------------------------------
# ALUMNOS
# ------------------------------------------

def listar_alumnos(supabase):
    respuesta = (
        supabase.table("alumno")
        .select("*, programa_estudios(nombres)")
        .order("id_alumno")
        .execute()
    )

    alumnos = respuesta.data or []

    # Agregar el nombre del programa para mostrarlo fácilmente
    for alumno in alumnos:
        programa = alumno.get("programa_estudios") or {}
        alumno["programa"] = programa.get("nombres", "")

    return alumnos


def crear_alumno(
    supabase,
    dni,
    nombres,
    apellidos,
    ciclo,
    telefono,
    direccion,
    id_programa
):
    datos = {
        "dni": str(dni),
        "nombres": nombres,
        "apellidos": apellidos,
        "ciclo": ciclo,
        "telefono": telefono,
        "direccion": direccion,
        "id_programa": int(id_programa)
    }

    respuesta = (
        supabase.table("alumno")
        .insert(datos)
        .execute()
    )

    return respuesta.data


# Alias para compatibilidad
def registrar_alumno(
    supabase,
    dni,
    nombres,
    apellidos,
    ciclo,
    telefono,
    direccion,
    id_programa
):
    return crear_alumno(
        supabase,
        dni,
        nombres,
        apellidos,
        ciclo,
        telefono,
        direccion,
        id_programa
    )


# ------------------------------------------
# CURSOS
# ------------------------------------------

def listar_cursos(supabase):
    respuesta = (
        supabase.table("curso")
        .select("*, programa_estudios(nombres)")
        .order("id_curso")
        .execute()
    )

    cursos = respuesta.data or []

    for curso in cursos:
        programa = curso.get("programa_estudios") or {}
        curso["programa"] = programa.get("nombres", "")

    return cursos


def crear_curso(
    supabase,
    nombre,
    ciclo,
    creditos,
    horas,
    id_programa
):
    datos = {
        "nombre": nombre,
        "ciclo": ciclo,
        "creditos": int(creditos),
        "horas": int(horas),
        "id_programa": int(id_programa)
    }

    respuesta = (
        supabase.table("curso")
        .insert(datos)
        .execute()
    )

    return respuesta.data


# Alias para compatibilidad
def registrar_curso(
    supabase,
    nombre,
    ciclo,
    creditos,
    horas,
    id_programa
):
    return crear_curso(
        supabase,
        nombre,
        ciclo,
        creditos,
        horas,
        id_programa
    )


# ------------------------------------------
# MATRÍCULAS
# ------------------------------------------

def registrar_matricula(supabase, id_alumno, periodo):
    """
    Registra una matrícula y asigna automáticamente
    los cursos del programa y ciclo del alumno.

    Requiere la función SQL:
    registrar_matricula_con_cursos
    """

    respuesta = supabase.rpc(
        "registrar_matricula_con_cursos",
        {
            "p_id_alumno": int(id_alumno),
            "p_periodo": str(periodo)
        }
    ).execute()

    return respuesta.data


def listar_matriculas(supabase):
    respuesta = (
        supabase.table("matricula")
        .select(
            "*, alumno(id_alumno, dni, nombres, apellidos, ciclo)"
        )
        .order("id_matricula", desc=True)
        .execute()
    )

    matriculas = respuesta.data or []

    return matriculas


# ------------------------------------------
# CURSOS ASIGNADOS
# ------------------------------------------

def listar_cursos_asignados(supabase):
    respuesta = (
        supabase.table("detalle_matricula")
        .select(
            "*, "
            "matricula(id_matricula, periodo, estado, "
            "alumno(id_alumno, dni, nombres, apellidos, ciclo)), "
            "curso(id_curso, nombre, ciclo, creditos, horas)"
        )
        .order("id_detalle")
        .execute()
    )

    return respuesta.data or []


# ------------------------------------------
# PAGOS
# ------------------------------------------

def registrar_pago(
    supabase,
    id_matricula,
    fecha_pago,
    monto,
    metodo,
    observacion=""
):
    datos = {
        "id_matricula": int(id_matricula),
        "fecha_pago": str(fecha_pago),
        "monto": float(monto),
        "metodo": metodo,
        "observacion": observacion
    }

    respuesta = (
        supabase.table("pago")
        .insert(datos)
        .execute()
    )

    return respuesta.data


def listar_pagos(supabase):
    respuesta = (
        supabase.table("pago")
        .select(
            "*, matricula(id_matricula, periodo, "
            "alumno(nombres, apellidos, dni))"
        )
        .order("id_pago", desc=True)
        .execute()
    )

    return respuesta.data or []
