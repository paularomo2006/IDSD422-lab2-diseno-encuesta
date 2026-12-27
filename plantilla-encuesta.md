# Plantilla de diseño — Encuesta de satisfacción (hito 1)

**Equipo:** 4 · **Integrantes:** Encalada Emanuel, Fogacho Eduardo, Tituaña Emily, Peñaloza Tabatha, Romo Paula  · **Fecha:** 26/10/2026

**Repositorio (fork):** github.com/paularomo2006/IDSD422-lab2-diseno-encuesta

**Enfoque del equipo (aprobado en clase):**  Precios - percepción frente a la competencia


## 1. Objetivo de la encuesta
Conocer qué opinan los clientes sobre los precios de Retail Andina en comparación con los diferentes supermercados de Quito. Con las respuestas se busca identificar qué porcentaje de personas considera que sus precios son bajos, altos o similares con respecto a los diferentes proveedores.
## 2. Población objetivo

- Población: Personas de 18 años o más, residentes de la ciudad de Quito, que realizan compras en RetailAndina al menos una vez al mes y participan en las compras del hogar.

- Límites y justificación: Se amplía el rango de edad con el propósito de incluir consumidores jóvenes y conocer las diferentes percepciones sobre los precios de RetailAndina, considerando que los hábitos de consumo y las responsabilidades económicas pueden variar según la edad.

## 3. Método de muestreo

- Método: Muestreo por conveniencia. 
- Tamaño y justificación:
Se buscará recolectar un total de 25 respuestas reales mediante un muestreo no probabilístico por conveniencia. Posteriormente, los participantes se clasificarán en tres grupos de edad: personas menores de 25 años, personas de 25 a 35 años y personas de 36 años o más.

El objetivo de realizar dicha separación por grupos de edad será comparar la percepción de los precios de RetailAndina, considerando que las responsabilidades económicas, los hábitos de consumo y las prioridades al momento de realizar compras pueden variar entre personas de distintas edades. Estas diferencias podrían influir directamente en la forma en que los clientes perciben los precios y en la manera en que los comparan con los de otros supermercados.

Adicionalmente, se incorporarán 75 respuestas simuladas con fines académicos, llegando a un total de 100 registros. Estas respuestas se diferenciarán de las reales mediante la columna Origen y no representarán información recolectada directamente de los clientes.

- Cómo se seleccionarán los participantes:
Los participantes serán todas aquellas personas fácilmente accesibles por los miembros del equipo. Por esto, entiéndase amigos, familiares o conocidos que, a su vez, cumplan con las características planteadas en la descripción de la población. Por esta razón, se utilizará un muestreo no probabilístico por conveniencia.

En el caso de haber personas que respondan a la encuesta y no cumplan los requisitos establecidos, sus respuestas no serán consideradas para el análisis final. De esta manera, se buscará trabajar únicamente con las personas que pertenezcan a la población definida.

Se deberá tener en cuenta que, debido al método de muestreo seleccionado, los resultados no podrán generalizarse a toda la población de clientes de RetailAndina.


- **Equivalente en código (Python o R):** Se utilizará el archivo
  encuesta_respuestas.csv para seleccionar las respuestas reales
  y verificar la cantidad de participantes por cada grupo de edad.

```python
import pandas as pd

df = pd.read_csv('plantillas/encuesta_respuestas.csv')

muestra = df[df['Origen'] == 'real'].copy()

print('Cantidad de respuestas reales:', len(muestra))
print(muestra['edad'].value_counts())
```
 

Muestra de la salida al ejecutar el código respectivo:  
![Salida del código de verificación de la muestra](figuras/verificacion_muestra.png)

El código utiliza el archivo encuesta_respuestas.csv, el cual contiene un total de 100 registros. Primero, se realiza un filtro mediante la columna Origen, con el fin de seleccionar únicamente las respuestas reales. Posteriormente, mediante la función len(), se obtiene la cantidad de respuestas reales y, utilizando la función value_counts(), se determina la cantidad de personas que pertenecen a cada grupo de edad. 

Como resultado de la ejecución del código, se obtuvieron 25 respuestas reales, de las cuales 12 corresponden a personas menores de 25 años, 5 a personas de 25 a 35 años y 8 a personas de 36 años o más. 
## 4. Cuestionario (5–10 preguntas)

| # | Pregunta | Tipo de variable | Dtype al cargar | Opciones / escala |
|---|---|---|---|---|
| 1 |¿Cuál es el principal motivo por el que elige comprar en RetailAndina?  |Categórica nominal |object |Precio, calidad, cercanía, variedad, promociones, otro  |
| 2 |¿Cómo considera los precios de RetailAndina en comparación con otros supermercados?  |Categórica ordinal |object |Mucho más económicos, Algo más económicos, Similares, Algo más caros, Mucho más caros, Aparte: No sabe o no puede comparar  |
| 3 |¿En qué rango de edad se encuentra?   |Categórica ordinal |object |Menos de 25 años, 25 a 35 años, 36 años o más |
| 4 |¿Qué tan atractivas considera las promociones y descuentos que ofrece RetailAndina?  |Categórica ordinal |object |1)Nada atractivas  2) Poco Atractivas 3)Neutral 4)Atractivas 5)Muy atractivas, Aparte: No conozco sus promociones  |
| 5 |¿En qué rango se ubica su gasto mensual aproximado en supermercados?   |Categórica ordinal  |object  |Menos de $100, Entre $100 - $250, Superior a $250   |
| 6 |¿Qué tan dispuesto o dispuesta estaría a inscribirse en un programa de fidelización de RetailAndina?   |Categórica ordinal  |object  |1)Nada dispuesto, 2)Poco dispuesto, 3)Neutral, 4)Dispuesto, 5)Muy dispuesto, Aparte: No sabe.   |
| 7 |¿Qué categoría de productos compra con más frecuencia?   |Categórica nominal  |object  |Abarrotes(arroz, lentejas,etc) Cárnicos, Lácteos, Limpieza del hogar, Cuidado personal, Bebidas, Otro(especifique)  |
| 8 |¿Con qué supermercado compara principalmente los precios de RetailAndina? | Categórica nominal | object | Supermaxi, Mi Comisariato, Coral, Tía, Otro (especifique), No compara precios |


*Nota: la columna "tipo de variable" usa la clasificación del cap. 3 (numérica continua/discreta, categórica binaria/ordinal). "Dtype al cargar" es cómo crees que llegará la columna en `df.dtypes`/`str()` (`int64`, `float64`, `str`/`object` según la versión de pandas). Pista: el dtype es una pista, no la clasificación — una ordinal puede llegar como `int`.*

## 5. Análisis de sesgos

| Sesgo potencial | Mitigación |
|---|---|
| 1. Sesgo de respuesta: Algunos participantes podrían no recordar correctamente los precios o promociones de RetailAndina y otros supermercados, lo que podría afectar sus comparaciones.  |Incluir opciones como "No sabe o no puede comparar" y "No conozco sus promociones". Además, realizar una prueba piloto del cuestionario y, cuando sea posible, utilizar precios de referencia para facilitar las comparaciones.  |
| 2. Sesgo de selección: Al encuestar principalmente a familiares, amigos y conocidos, es posible que sus opiniones no representen a todos los clientes de RetailAndina. |Se buscará encuestar a personas de diferentes grupos de edad y de distintos círculos sociales, con el fin de evitar concentrar las respuestas en un solo grupo. Además, se declarará que el muestreo será no probabilístico por conveniencia y que los resultados obtenidos no podrán generalizarse a toda la población de clientes de RetailAndina. |

## 6. Confidencialidad (RA3)

- Datos personales que se piden y por qué:
En este caso, no será necesario pedir nombres, números de cédula, teléfonos ni correos electrónicos. Solo necesitaremos conocer el rango de edad, ya que, con esa información, a cada persona se la podrá segmentar de acuerdo con el grupo al que pertenece: menores de 25 años, personas de 25 a 35 años y personas de 36 años o más.

- Plan de anonimización (qué se quita o codifica antes de compartir):
Como la encuesta no solicitará datos personales que identifiquen directamente a los participantes, se mantendrá la confidencialidad de sus respuestas. Sin embargo, antes de entregar el archivo final, procederemos con la revisión de las respuestas de texto para asegurarnos de borrar cualquier nombre propio o dato personal que el cliente haya escrito por accidente. También se revisarán las fechas y horas registradas para evitar la identificación indirecta de los participantes.

## 7. Verificación con herramientas (Python/R)

*Escribe `scripts/verificacion_encuesta.py` (o `.R`): debe cargar `plantillas/encuesta_respuestas.csv` y reportar los tipos de cada columna, los datos faltantes por columna y la distribución de `satisfaccion_general` y `recomendaria`. Incluye la salida y responde:*

- ¿Coinciden los tipos con tu predicción de la sección 4?
- ¿Cuántos datos faltantes hay por columna?

*Ejecuta el script sobre el CSV final (separa con un filtro de la columna `origen` las filas reales de las simuladas): ¿qué resultado delataría un sesgo de **no respuesta** y cuál un sesgo de **respuesta**? Escribe tu interpretación usando solo las respuestas reales.*
