# Proyecto Final - Mini Pipeline de Análisis de Texto y Estadísticas

## Descripción

Este proyecto fue desarrollado para la materia de Programación I.

El objetivo es construir un sistema capaz de analizar textos utilizando conceptos básicos de Procesamiento de Lenguaje Natural (NLP). El programa recibe un archivo de texto como entrada, realiza distintas etapas de procesamiento y genera un reporte con estadísticas y métricas relevantes.

---

## Integrantes

- Luciano Nery Reynoso Orozco
- Silvia Regina Vieyra Barroso

---

## Objetivos del Proyecto

El sistema debe ser capaz de:

- Leer archivos de texto.
- Calcular estadísticas básicas del contenido.
- Realizar limpieza y normalización del texto.
- Aplicar técnicas básicas de NLP.
- Calcular diversidad léxica.
- Encontrar las palabras más frecuentes.
- Realizar un análisis de sentimiento básico.
- Mostrar un reporte final con los resultados obtenidos.

---

## Funcionalidades

### Estadísticas Básicas

El programa calcula:

- Número total de palabras.
- Número total de caracteres.
- Número de caracteres sin espacios.
- Número total de oraciones.
- Longitud promedio de palabras.
- Longitud promedio de oraciones.

### Procesamiento de Lenguaje Natural (NLP)

El sistema implementa:

- Conversión a minúsculas.
- Eliminación de signos de puntuación.
- Tokenización.
- Eliminación de palabras vacías (stop words).
- Cálculo de diversidad léxica (Type-Token Ratio).
- Obtención de las 5 palabras más frecuentes.

### Análisis de Sentimiento

Se utiliza un diccionario de polaridad para:

- Identificar palabras positivas.
- Identificar palabras negativas.
- Calcular un puntaje acumulado.
- Clasificar el texto como:
  - Positivo
  - Neutro
  - Negativo

---

## Estructura del Proyecto

```text
Proyecto-programacion/
│
├── main.py
├── lector.py
├── estadisticas.py
├── limpieza.py
├── stopwords.py
├── sentimiento.py
├── reporte.py
├── README.md
└── textos/<img width="733" height="2268" alt="image" src="https://github.com/user-attachments/assets/7b0502f5-a746-4bd8-9f66-6cc934aaabc0" />

