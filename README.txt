SISTEMA DE GESTIÓN DE ALUMNOS - PROYECTO COMPLETO

ESTRUCTURA:
- app.py: aplicación Streamlit.
- servicios.py: consultas y operaciones con Supabase.
- modelos.py: clases de datos.
- requirements.txt: dependencias de Python.
- .streamlit/: ejemplo de Secrets para conexión.
- database/: esquema SQL y guía de base de datos.
- assets/: recursos visuales institucionales.
- docs/: documentación para explicar el proyecto.
- tests/: guía de pruebas funcionales.
- .github/workflows/: espacio para automatizaciones de GitHub.
- .gitignore: evita subir claves y archivos temporales.

CONFIGURACIÓN:
1. Descomprime el ZIP y abre la carpeta raíz en Visual Studio Code.
2. Haz copia de seguridad de tu proyecto y de la base de datos existente.
3. El archivo database/schema.sql está diseñado para una base nueva/vacía.
   Si ya tienes tablas o alumnos, NO lo ejecutes completo sin revisar antes
   las columnas y relaciones existentes.
4. En Supabase crea una cuenta administradora en Authentication > Users.
5. Copia .streamlit/secrets.toml.example como .streamlit/secrets.toml y coloca
   SUPABASE_URL y SUPABASE_KEY (clave publishable).
6. Instala: py -m pip install -r requirements.txt
7. Ejecuta: py -m streamlit run app.py

PUBLICACIÓN:
- Sube el contenido del proyecto a un repositorio GitHub.
- No subas .streamlit/secrets.toml.
- En Streamlit Cloud configura SUPABASE_URL y SUPABASE_KEY en Settings > Secrets.

SEGURIDAD:
El SQL configura políticas para el rol authenticated. La política incluida da
acceso completo a los datos a cualquier usuario autenticado, por lo que solo
deben crearse cuentas para personal autorizado. Para distintos permisos por
rol se requieren políticas RLS específicas. Nunca publiques service_role.
