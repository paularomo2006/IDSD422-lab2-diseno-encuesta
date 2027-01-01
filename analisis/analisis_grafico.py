"""Avance del Hito 2: análisis descriptivo y gráfico de RetailAndina."""

from pathlib import Path

import pandas as pd

raiz = Path(__file__).resolve().parents[1]
encuesta = pd.read_csv(raiz / "plantillas" / "encuesta_respuestas.csv")
encuesta.columns = encuesta.columns.str.strip().str.lower()

# 1. Datos y verificación
print("=== Dimensiones ===")
print(encuesta.shape)

print("\n=== Primeras filas ===")
print(encuesta.head())

print("\n=== Tipos de datos ===")
print(encuesta.dtypes)

print("\n=== Datos faltantes ===")
print(encuesta.isna().sum())

print("\n=== Filas duplicadas ===")
print(encuesta.duplicated().sum())

print("\n=== Índice único ===")
print(encuesta["indice"].is_unique)

print("\n=== Origen de las respuestas ===")
resumen_origen = encuesta["origen"].value_counts(dropna=False).to_frame("n")
resumen_origen["porcentaje"] = (
    resumen_origen["n"] / len(encuesta) * 100
).round(2)
print(resumen_origen)

# Comprobación de los formatos temporales; no modifica las fechas ni horas.
fecha_iso = pd.to_datetime(encuesta["fecha"], format="%Y-%m-%d", errors="coerce")
hora_valida = pd.to_datetime(encuesta["hora"], format="%H:%M:%S", errors="coerce")
print("\n=== Formatos temporales ===")
print("Fechas no válidas en formato AAAA-MM-DD:", fecha_iso.isna().sum())
print("Horas no válidas en formato HH:MM:SS:", hora_valida.isna().sum())
if fecha_iso.isna().any():
    fecha_alternativa = pd.to_datetime(
        encuesta["fecha"], format="%Y-%d-%m", errors="coerce"
    )
    print("Fechas no válidas en formato AAAA-DD-MM:",
          fecha_alternativa.isna().sum())
    print("Revisar el formato original antes de modificar las fechas.")

# Homologación únicamente en memoria
variante_tuti = "Tuti, los precios son muy bajos y la calidad de los productos muy buena"
print("\n=== Homologación de competencia ===")
print("Variantes textuales detectadas:", encuesta["competencia"].eq(variante_tuti).sum())
encuesta["competencia"] = encuesta["competencia"].replace(variante_tuti, "Tuti")
print("Frecuencia de Tuti:", encuesta["competencia"].eq("Tuti").sum())


# Tuti se admite como respuesta abierta de «Otro (especifique)».
opciones = {
    "motivo": ["Precio", "Calidad", "Cercanía", "Variedad", "Promociones", "Otro"],
    "percepcion_precios": [
        "Mucho más económicos", "Algo más económicos", "Similares",
        "Algo más caros", "Mucho más caros", "No sabe o no puede comparar"
    ],
    "edad": ["Menos de 25 años", "25 a 35 años", "36 años o más"],
    "promociones": [
        "1 Nada atractivas", "2 Poco atractivas", "3 Neutral",
        "4 Atractivas", "5 Muy atractivas", "No conozco sus promociones"
    ],
    "gasto": ["Menos de $100", "Entre $100 - $250", "Superior a $250"],
    "fidelizacion": [
        "1 Nada dispuesto", "2 Poco dispuesto", "3 Neutral",
        "4 Dispuesto", "5 Muy dispuesto", "No sabe"
    ],
    "categoria_frecuente": [
        "Abarrotes(arroz, lentejas,etc)", "Cárnicos", "Lácteos",
        "Limpieza del hogar", "Cuidado personal", "Bebidas", "Otro(especifique)"
    ],
    "competencia": [
        "Supermaxi", "Mi Comisariato", "Coral", "Tía", "Tuti",
        "No compara precios", "Otro (especifique)"
    ],
    "origen": ["real", "simulada"]
}

print("\n=== Categorías observadas y verificación del cuestionario ===")
for variable, categorias in opciones.items():
    frecuencias = encuesta[variable].value_counts(dropna=False)
    print("\n", variable)
    print(frecuencias)
    observadas = set(encuesta[variable].dropna().astype(str))
    fuera_de_opciones = sorted(observadas - set(categorias))
    sin_respuestas = [categoria for categoria in categorias if categoria not in observadas]
    print("Categorías por revisar:", fuera_de_opciones or "Ninguna")
    print("Opciones sin observaciones:", sin_respuestas or "Ninguna")
    print("Total de respuestas:", frecuencias.sum())

# 2. Clasificación de variables
clasificacion = pd.DataFrame([
    ("indice", "Identificador nominal", "Distingue registros; no mide una característica.",
     "No aplica", "Histograma"),
    ("fecha", "Temporal", "Fecha de respuesta.", "Serie de frecuencias por fecha", "Pastel"),
    ("hora", "Temporal", "Hora de respuesta.", "Barras por franjas horarias", "Pastel"),
    ("motivo", "Categórica nominal", "Motivos sin orden natural.", "Barras", "Histograma"),
    ("percepcion_precios", "Categórica ordinal", "Niveles de percepción ordenados.",
     "Barras ordenadas", "Pastel"),
    ("edad", "Categórica ordinal", "Rangos de edades ordenados.", "Barras ordenadas", "Densidad"),
    ("promociones", "Categórica ordinal", "Escala ordenada de valoración de 1 a 5.",
     "Barras ordenadas", "Pastel"),
    ("gasto", "Categórica ordinal", "Rangos monetarios ordenados.",
     "Barras ordenadas", "Histograma o densidad"),
    ("fidelizacion", "Categórica ordinal", "Escala ordenada de disposición de 1 a 5.",
     "Barras ordenadas", "Pastel"),
    ("categoria_frecuente", "Categórica nominal", "Tipos de productos sin orden natural.",
     "Barras", "Histograma"),
    ("competencia", "Categórica nominal", "Supermercados sin jerarquía natural.",
     "Barras horizontales", "Pastel"),
    ("origen", "Categórica binaria", "Distingue respuestas reales y simuladas.",
     "Barras o pastel", "Histograma")
], columns=["variable", "tipo", "justificacion", "grafico_adecuado", "grafico_a_evitar"])

print("\n=== Clasificación de variables ===")
print(clasificacion.to_string(index=False))
print("\nTodas las columnas clasificadas:",
      set(encuesta.columns) == set(clasificacion["variable"]))
print("Edad y gasto son rangos ordinales, no mediciones cuantitativas exactas.")

# 5. Forma, centro, dispersión y percentiles
MAPA_PROMOCIONES = {
    "1 Nada atractivas": 1,
    "2 Poco atractivas": 2,
    "3 Neutral": 3,
    "4 Atractivas": 4,
    "5 Muy atractivas": 5,
}

MAPA_FIDELIZACION = {
    "1 Nada dispuesto": 1,
    "2 Poco dispuesto": 2,
    "3 Neutral": 3,
    "4 Dispuesto": 4,
    "5 Muy dispuesto": 5,
}

CUANTILES_OBJETIVO = [0.10, 0.25, 0.50, 0.75, 0.90]

def calcular_metricas_distribucion(serie: pd.Series, mapa: dict, etiqueta: str, unidad: str) -> dict:
    valores = serie.map(mapa).dropna()
    q = valores.quantile(CUANTILES_OBJETIVO)
    media = float(valores.mean())
    mediana = float(q.loc[0.50])
    return {
        "variable": etiqueta,
        "unidad": unidad,
        "n_validos": int(len(valores)),
        "excluidos_no_numericos": int(serie.notna().sum() - len(valores)),
        "min": float(valores.min()),
        "max": float(valores.max()),
        "rango": float(valores.max() - valores.min()),
        "media": media,
        "mediana_q2": mediana,
        "diff_media_mediana": media - mediana,
        "desv_std": float(valores.std()),
        "iqr": float(q.loc[0.75] - q.loc[0.25]),
        "skew": float(valores.skew()),
        "modas": [float(m) for m in valores.mode().tolist()],
        "p10": float(q.loc[0.10]),
        "q1": float(q.loc[0.25]),
        "q3": float(q.loc[0.75]),
        "p90": float(q.loc[0.90]),
    }

resumen_punto_5 = pd.DataFrame([
    calcular_metricas_distribucion(encuesta["promociones"], MAPA_PROMOCIONES, "promociones", "puntos (1-5)"),
    calcular_metricas_distribucion(encuesta["fidelizacion"], MAPA_FIDELIZACION, "fidelizacion", "puntos (1-5)"),
])
