### pandas (panel data) ###
# https://www.youtube.com/watch?v=TJPaX5AKBcU&t=22s

import pandas as pd

# SERIES: es como a partir de como pandas funciona

# 1. Crear una serie a partir de una lista
altura_list = [178,165,155,181,176,189,190,156]
altura = pd.Series(altura_list)
print(altura)
# Empieza índice 0 = python

# Inspeccionar los primeros 5 elementos
print(altura.head())
# Inspeccionar los primeros 3 elementos
print(altura.head(3))



# 2. Ordenar los valores de la serie
print(altura.sort_values()) # Menor a mayor default
# NO ALTERA EL ORIGINAL, solo se ordena



# 3. Obtención de estadísticos
print(altura.min())
print(altura.max())
print(altura.mean())
print(altura.sum())
print(altura.describe())
print(altura.count()) 

print(altura[altura>170]) # Solo valores > 170


## TABLAS = DATAFRAMES (pd lo entiende como colección de series)

# 1. Crear un Dataframe
datos={"Nombre":["Sergio","Jean","María","William","Bastian"],
       "Apellido Pat":["Negrete","Vidrio","Feria","Valdovinos","Richardson"],
       "Apellido Mat":["Terán","Piñeda","Núñez","López","De La Fuente"],
       "Edad":[18,23,22,22,17],
       "Altura":[163,166,185,155,187],
       "Peso":[90.9,61.3,77.1,84.6,87.0]}
amigos = pd.DataFrame(datos)

amigos.index = range(1, len(amigos) + 1)
amigos.index.name = "Id"
print(amigos)

# Descripción general
print(amigos.describe())

print(amigos.Edad)
print(amigos[amigos.Edad<23])
print(amigos[amigos.Edad<23].Edad)



# 2. Importar archivo en un Dataframe
# amigos = pd.read_excel("./amigos.xlsx",index_col="Id") # Índice tendrá nombre de columna "Id"



# 3. MERGE para unir dos tablas
datos={"Num Control":["SeNeTe01","JeViPi02","MaFeNú03","WiVaLó04","BaRiDe05"],
       "Carrera":["Lic. en nutriología","Ing. química","Lic. en derecho","Lic. en sistemas","Ing. mecatrónica"],
       "Semestre":[7,8,6,2,10],
       "Inscripción":["2015-05-20","2015-05-02","2015-05-09","2016-12-03","2018-12-01"],
       "Id Persona":[1,2,3,4,5]}
universidad = pd.DataFrame(datos)
print(universidad)

estudiantes = amigos.merge(universidad, left_on = "Id", right_on= "Id Persona")
print(estudiantes)



# 4. Cambiar todas las letras a mayúscula en una columna
print(estudiantes.loc[:,"Num Control"].str.upper()) # No modificar original

# Para MODIFICAR el Dataframe ORIGINAL
estudiantes.loc[:,"Num Control"] = estudiantes.loc[:,"Num Control"].str.upper()
print(estudiantes)

estudiantes.loc[:,"Carrera"] = estudiantes.loc[:,"Carrera"].str.title() # 1a mayúscula resto minúsculas
print(estudiantes)



# 5. Agregar columna
estudiantes["Inscripción"] = pd.to_datetime(estudiantes["Inscripción"], format="%Y-%m-%d")
estudiantes["Año"] = estudiantes.Inscripción.dt.year
print(estudiantes)

estudiantes["Año/Mes"] = estudiantes.Inscripción.dt.strftime("%Y/%m")
print(estudiantes)



# 6. Filtrar Dataframe
licenciados = estudiantes[estudiantes.loc[:,"Carrera"].str.contains("Lic")]
print(licenciados)



# 7. ANALIZAR Dataframe

# Contra los licenciados inscritos por cada año
lic_x_año = licenciados.groupby(by="Año").size()
print(lic_x_año)
# Graficarlo con matplotlib
import matplotlib.pyplot as plt
lic_x_año.plot(kind="bar")
plt.title("Inscripción de licenciados por año")
plt.show()

# CREAR TABLAS DINÁMICAS
# Contar la cantidad de alumnos inscritos en cada año separado por licenciatura
ingresos = licenciados.pivot_table(index="Año",columns="Carrera",values="Edad",aggfunc="count",fill_value=0)
print(ingresos)
# Graficado
ingresos.plot() # Si no se determina el tipo, matplotlib lo determinará
plt.title("Ingresos en cada carrera por año")
plt.show()



# 8. FUNCIÓN IMPORTANTE: ".iloc[]" permite seleccionar filas y columnas de un DataFrame utilizando posiciones numéricas (índices enteros)
# ESTRUCTURA: estudiantes.iloc[filas, columnas]
print(estudiantes.iloc[0]) # Sergio
print(estudiantes.iloc[1]) # Jean
print(estudiantes.iloc[2]) # María
print(estudiantes.iloc[3]) # William
print(estudiantes.iloc[4]) # Bastian
print(estudiantes.iloc[[0, 2, 4]]) # LISTA: Esto selecciona a Sergio, María y Bastian

print(estudiantes.iloc[:, 0]) # Todos los nombres
print(estudiantes.iloc[:, 3]) # Todas las edades
print(estudiantes.iloc[:, 4]) # Todas las alturas
print(estudiantes.iloc[:, 5]) # Todos los pesos
print(estudiantes.iloc[:, [0, 3, 4]]) # Nombre, Edad y Altura de todos los estudiantes

print(estudiantes.iloc[4, 4]) # altura de Bastian

print(estudiantes.iloc[0:3, :]) # 0:3 → filas desde la posición 0 hasta la 2. # : → todas las columnas. # Seleccionamos a Sergio, Jean y María con toda su información



# 9. OTRAS FUNCIONES IMPORTANTES

## Conocer la estructura de los datos:

# .info(): conocer la estructura de los datos. Muestra información general del DataFrame: número de filas, columnas, tipos de datos y valores no nulos.
print(estudiantes.info())

# .shape: muestra dimensiones de Dataframe: (filas, columnas)
print(estudiantes.shape)

# .columns: muestra los nombres de todas las columnas.
print(estudiantes.columns)

# .dtypes: muestra el tipo de dato de cada columna.
print(estudiantes.dtypes)


## Detectar y eliminar datos ausentes:

# .isna(): Detecta los valores ausentes (NaN o None).
print(estudiantes.isna())
print(estudiantes.isna().sum())

# .dropna(): Elimina las filas que contienen valores ausentes.
estudiantes_limpios = estudiantes.dropna()
print(estudiantes_limpios)

""" Importante: eliminar datos ausentes no siempre es lo correcto.
En un estudio de expresión génica, por ejemplo, un valor ausente no necesariamente significa expresión cero.
Hay que investigar su origen antes de decidir qué hacer. """


## Sustituir valores ausentes:

# .fillna(): sustituye los valores ausentes por un valor determinado.

# Los valores ausentes de expresión se han sustituido por 0
"""genes["Expresión"] = genes["Expresión"].fillna(0)"""

# Los valores ausentes de expresión se han sustituido por la media
"""genes["Expresión"] = genes["Expresión"].fillna(genes["Expresión"].mean())"""

""" Importante: sustituir valores ausentes por 0 o por la media no siempre es adecuado.
Depende del origen de los datos y del análisis que queramos realizar. """


## Contar frecuencias:

# .value_counts(): cuenta cuántas veces aparece cada valor diferente de una columna.
print(estudiantes["Carrera"].value_counts())

# Aplicación en bioinformática: contar cuántas veces aparece cada gen o categoría.
"""print(genes["Expresión"].value_counts())"""


## Identificar valores diferentes:

# .unique(): devuelve los valores diferentes de una columna.
print(estudiantes["Carrera"].unique())

# .nunique(): cuenta cuántos valores diferentes existen en una columna.
print(estudiantes["Carrera"].nunique())


## Cambiar el tipo de dato:

# .astype(): permite convertir una columna a otro tipo de dato.

# Convertir Edad a entero (int).
estudiantes["Edad"] = estudiantes["Edad"].astype(int)

# Convertir una columna de expresión génica a decimal (float).
"""datos["Expresión"] = datos["Expresión"].astype(float)"""

# Convertir una columna a texto (str).
"""datos["Gen"] = datos["Gen"].astype(str)"""


## Ordenar los datos:

# .sort_values(): ordena los datos según los valores de una columna.
# Por defecto, ordena de menor a mayor.
print(estudiantes.sort_values(by="Edad"))

# ascending=False: ordena de mayor a menor.
print(estudiantes.sort_values(by="Edad", ascending=False))

# Aplicación en bioinformática: ordenar genes según su nivel de expresión.
"""genes_ordenados = genes.sort_values(by="Expresión", ascending=False)"""


## Eliminar registros duplicados:

# .duplicated(): detecta las filas duplicadas. Devuelve True o False.
print(estudiantes.duplicated())

# .drop_duplicates(): elimina las filas completamente duplicadas.
estudiantes = estudiantes.drop_duplicates()

# Eliminar duplicados teniendo en cuenta únicamente una columna.
"""datos = datos.drop_duplicates(subset="Gen")"""

""" Importante: que un gen aparezca varias veces no significa necesariamente que los datos estén duplicados.
Puede haber varias muestras o réplicas experimentales del mismo gen. """


## Calcular correlaciones:

# .corr(): calcula la correlación entre las columnas numéricas de un DataFrame.
print(estudiantes.corr(numeric_only=True))

# Por defecto utiliza el método de Pearson.
# También podemos utilizar Spearman.
"""print(datos.corr(method="spearman", numeric_only=True))"""

""" Interpretación:
+1 = correlación positiva perfecta.
 0 = ausencia de correlación lineal.
-1 = correlación negativa perfecta.

Importante: correlación no significa causalidad. """


## Calcular percentiles:

# .quantile(): calcula el percentil correspondiente a una variable numérica.

# Percentil 25.
print(estudiantes["Edad"].quantile(0.25))

# Percentil 50 (mediana).
print(estudiantes["Edad"].quantile(0.50))

# Percentil 75.
print(estudiantes["Edad"].quantile(0.75))

# Aplicación en bioinformática: calcular percentiles de expresión génica.
"""print(genes["Expresión"].quantile(0.90))"""


## Unir DataFrames:

# pd.concat(): permite unir varios DataFrames por filas o columnas.

# Unir dos DataFrames con las mismas columnas, uno debajo del otro.
"""datos_finales = pd.concat([datos1, datos2])"""

# axis=1: unir DataFrames por columnas.
"""datos_finales = pd.concat([datos1, datos2], axis=1)"""


## Cambiar nombres de columnas:

# .rename(): permite cambiar el nombre de una o varias columnas.
estudiantes = estudiantes.rename(columns={"Edad": "Edad_años"})
print(estudiantes)
estudiantes = estudiantes.rename(columns={"Edad_años": "Edad"})

# Se pueden cambiar varios nombres simultáneamente.
"""datos = datos.rename(columns={"Gen": "ID_Gen", "Expresión": "Nivel_Expresión"})"""


## Eliminar filas o columnas:

# .drop(): permite eliminar filas o columnas.

# Eliminar una columna.
estudiantes = estudiantes.drop(columns=["Año/Mes"])

# Eliminar varias columnas.
"""datos = datos.drop(columns=["Columna1", "Columna2"])"""

# Eliminar una fila según su índice.
"""datos = datos.drop(index=0)"""


## Seleccionar valores aleatoriamente:

# .sample(): selecciona una muestra aleatoria de filas de un DataFrame.

# Seleccionar 3 estudiantes aleatoriamente.
print(estudiantes.sample(n=3))

# frac=0.5: seleccionar aleatoriamente el 50% de las filas.
print(estudiantes.sample(frac=0.5, random_state=42))

""" random_state=42 permite obtener la misma selección aleatoria
cuando volvemos a ejecutar el código. """


## Obtener los valores más grandes o pequeños:

# .nlargest(): selecciona las n filas con los valores más grandes de una columna.
print(estudiantes.nlargest(3, "Altura"))

# .nsmallest(): selecciona las n filas con los valores más pequeños de una columna.
print(estudiantes.nsmallest(3, "Altura"))

# Aplicación en bioinformática: identificar los 10 genes con mayor expresión.
"""genes.nlargest(10, "Expresión")"""


## Calcular varios estadísticos simultáneamente:

# .agg(): permite aplicar varias funciones estadísticas a una columna.
print(estudiantes["Edad"].agg(["mean", "median", "std", "min", "max"]))

# Aplicación en bioinformática: analizar la expresión génica.
"""print(genes["Expresión"].agg(["mean", "median", "std", "min", "max"]))"""


## Filtrar datos mediante expresiones:

# .query(): permite filtrar filas utilizando condiciones.
print(estudiantes.query("Edad < 23"))

# También permite utilizar varias condiciones.
print(estudiantes.query("Edad < 23 and Altura > 170"))

# Aplicación en bioinformática: seleccionar genes con expresión superior a 5.
"""genes_filtrados = genes.query("Expresión > 5")"""
