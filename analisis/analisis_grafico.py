import pandas as pd

encuesta = pd.read_csv("plantillas/encuesta_respuestas.csv")
encuesta.columns = encuesta.columns.str.strip().str.lower()

# 1. Verificación de datos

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

print("\n=== Origen de las respuestas ===")
print(encuesta["origen"].value_counts())

print("\n=== Porcentaje por origen ===")
print(encuesta["origen"].value_counts(normalize=True).mul(100).round(2))

print("\n=== Categorías por variable ===")

for columna in encuesta.select_dtypes(include=["object", "string"]).columns:
    if columna not in ["fecha", "hora", "indice"]:
        print("\n", columna)
        print(encuesta[columna].value_counts(dropna=False))

# Normalización de categorías

encuesta["competencia"] = encuesta["competencia"].replace(
    "Tuti, los precios son muy bajos y la calidad de los productos muy buena",
    "Tuti"
)

print("\n=== Categorías de competencia normalizadas ===")
print(encuesta["competencia"].value_counts())