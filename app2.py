
from openai import OpenAI
from datetime import datetime
from docx import Document

import os
import streamlit as st

client = OpenAI()

st.set_page_config(page_title="Generador de Demanda por Despido", layout="centered")

st.title("📄 Generador de Demanda por Despido")
st.write("Rellena los datos y genera automáticamente el documento en Word.")

# ------------------------
# FORMULARIO
# ------------------------

with st.form("demanda_form"):

    tipo_despido = st.selectbox(
        "Tipo de despido",
        ["Disciplinario", "Objetivo", "Colectivo", "Fin de contrato", "Otro"]
    )

    fecha_efectos = st.date_input("Fecha de efectos del despido")

    antiguedad = st.text_input(
        "Antigüedad (ej: 10/05/2021 o 3 años y 2 meses)"
    )

    salario = st.number_input(
        "Salario mensual bruto (€)",
        min_value=0.0,
        step=100.0
    )

    submit = st.form_submit_button("Generar Demanda")

# ------------------------
# GENERAR DEMANDA
# ------------------------

if submit:

    prompt = f"""
    Genera una DEMANDA POR DESPIDO estructurada para Juzgado de lo Social en España.

    Datos:
    - Tipo de despido: {tipo_despido}
    - Fecha efectos: {fecha_efectos}
    - Antigüedad: {antiguedad}
    - Salario mensual bruto: {salario} €

    Estructura:
    1. Encabezamiento
    2. Hechos numerados
    3. Fundamentos de Derecho (genéricos)
    4. Suplico
    5. Documentos que se acompañan

    No inventes datos no proporcionados.
    """

    with st.spinner("Generando demanda con IA..."):

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            max_output_tokens=1800
        )

        texto_demanda = response.output_text

        # Crear DOCX
        doc = Document()
        doc.add_heading("DEMANDA POR DESPIDO", level=1)

        for linea in texto_demanda.split("\n"):
            doc.add_paragraph(linea)

        file_name = f"Demanda_{datetime.today().strftime('%Y%m%d')}.docx"
        doc.save(file_name)

    st.success("Demanda generada correctamente ✅")

    with open(file_name, "rb") as file:
        st.download_button(
            label="📥 Descargar Demanda",
            data=file,
            file_name=file_name,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )