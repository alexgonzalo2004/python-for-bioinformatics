
# ============================================================
# SCIPY
# ============================================================

# SciPy es una librería de Python que contiene herramientas
# para realizar cálculos científicos, matemáticos y estadísticos.
#
# Se utiliza habitualmente junto con NumPy y Pandas.
#
# En bioinformática y bioestadística es especialmente útil para:
# - Realizar pruebas estadísticas.
# - Calcular probabilidades y distribuciones.
# - Analizar correlaciones.
# - Calcular distancias entre muestras.
# - Ajustar modelos matemáticos a datos experimentales.
#
# SciPy está organizada en diferentes módulos.
#
# Los más importantes para nuestro ámbito son:
#
# scipy.stats      -> Estadística y probabilidad.
# scipy.spatial    -> Distancias y geometría.
# scipy.optimize   -> Optimización y ajuste de modelos.
# scipy.sparse     -> Matrices dispersas.
#
# Importamos los módulos que utilizaremos habitualmente.


import numpy as np
from scipy import stats
from scipy.spatial.distance import pdist, squareform, cdist
from scipy.optimize import curve_fit
from scipy import sparse


# ============================================================
# 1. SCIPY.STATS: CONCEPTOS BÁSICOS
# ============================================================

# scipy.stats es uno de los módulos más importantes de SciPy.
#
# Contiene funciones para describir datos, calcular probabilidades,
# trabajar con distribuciones y realizar pruebas estadísticas.
#
# Por ejemplo, podemos utilizarlo para calcular:
#
# Media             -> stats.describe() o np.mean().
# Desviación típica -> np.std().
# Mediana           -> np.median().
# Correlaciones     -> stats.pearsonr().
# Pruebas estadísticas -> stats.ttest_ind().
#
# Aunque NumPy ya permite realizar muchos cálculos estadísticos,
# SciPy incorpora funciones estadísticas más avanzadas.


# Datos de ejemplo
datos = np.array([10, 12, 14, 15, 18, 20, 22, 25])

# Descripción estadística de los datos
resultado = stats.describe(datos)

print(resultado)

# El resultado contiene:
#
# nobs     -> Número de observaciones.
# minmax   -> Valor mínimo y máximo.
# mean     -> Media.
# variance -> Varianza muestral.
# skewness -> Asimetría de la distribución.
# kurtosis -> Curtosis de la distribución.


# ============================================================
# 2. ESTADÍSTICA DESCRIPTIVA
# ============================================================

# Antes de realizar pruebas estadísticas, es importante
# conocer las características de los datos.
#
# Podemos calcular medidas de tendencia central y dispersión.
#
# Estas funciones también existen en NumPy, pero es importante
# conocerlas porque se utilizan constantemente en el análisis.


datos = np.array([10, 12, 14, 15, 18, 20, 22, 25])

# Media
print(stats.tmean(datos))

# Mediana
print(np.median(datos))

# Moda
print(stats.mode(datos))

# Desviación estándar
print(np.std(datos, ddof=1))

# Error estándar de la media (SEM)
print(stats.sem(datos))

# Percentiles
print(np.percentile(datos, [25, 50, 75]))


# IMPORTANTE:
#
# ddof=1 calcula la desviación estándar muestral.
# ddof=0 calcula la desviación estándar poblacional.
#
# El error estándar de la media (SEM) indica la precisión
# con la que estimamos la media de una población.
#
# No debe confundirse con la desviación estándar (SD):
#
# SD  -> Variabilidad de los datos.
# SEM -> Incertidumbre de la media estimada.


# ============================================================
# 3. PRUEBAS DE HIPÓTESIS: T-TEST
# ============================================================

# Las pruebas de hipótesis permiten evaluar si existen
# diferencias estadísticamente significativas entre grupos.
#
# En experimentos biológicos es habitual comparar:
# - Grupo control frente a tratamiento.
# - Células tratadas frente a no tratadas.
# - Diferentes condiciones experimentales.
#
# Una de las pruebas más utilizadas es el t-test.
#
# El resultado proporciona:
#
# statistic -> Estadístico de la prueba.
# pvalue    -> Valor p.
#
# Habitualmente se utiliza un nivel de significación de 0.05.
#
# Si p < 0.05:
# Se rechaza la hipótesis nula, bajo el modelo de la prueba.
#
# Si p >= 0.05:
# No hay evidencia suficiente para rechazar la hipótesis nula.
#
# IMPORTANTE:
# Un valor p no indica la probabilidad de que la hipótesis nula
# sea verdadera ni mide la importancia biológica del efecto.


# Datos de ejemplo
control = np.array([10, 12, 11, 13, 12, 14, 11, 10])
tratamiento = np.array([15, 17, 16, 18, 14, 16, 17, 15])

# t-test para dos grupos independientes
resultado = stats.ttest_ind(
    control,
    tratamiento,
    equal_var=False
)

print("Estadístico:", resultado.statistic)
print("Valor p:", resultado.pvalue)

# equal_var=False aplica el t-test de Welch.
#
# Es una opción recomendable cuando no queremos asumir
# que los dos grupos tienen la misma varianza.


# ============================================================
# 4. T-TEST PARA MUESTRAS RELACIONADAS: ttest_rel()
# ============================================================

# Cuando comparamos dos mediciones realizadas sobre los mismos
# individuos o muestras, utilizamos un t-test pareado.
#
# Por ejemplo:
# - Medición antes y después de un tratamiento.
# - Expresión génica antes y después de una intervención.
#
# A diferencia del t-test independiente, aquí las observaciones
# están relacionadas entre sí.


# Datos de ejemplo: mediciones antes y después
antes = np.array([10, 12, 11, 13, 12, 14])
despues = np.array([13, 14, 14, 15, 15, 17])

# t-test pareado
resultado = stats.ttest_rel(antes, despues)

print("Estadístico:", resultado.statistic)
print("Valor p:", resultado.pvalue)


# ============================================================
# 5. PRUEBAS NO PARAMÉTRICAS
# ============================================================

# Las pruebas no paramétricas permiten comparar grupos sin
# asumir que los datos siguen una distribución normal.
#
# Son especialmente útiles cuando:
# - Los datos no cumplen determinados supuestos paramétricos.
# - Tenemos muestras pequeñas.
# - Trabajamos con datos ordinales.
#
# Dos pruebas importantes son:
#
# Mann-Whitney U -> Dos grupos independientes.
# Wilcoxon      -> Dos muestras relacionadas.


# DATOS DE EJEMPLO
control = np.array([10, 12, 11, 13, 12, 14, 11, 10])
tratamiento = np.array([15, 17, 16, 18, 14, 16, 17, 15])

# Mann-Whitney U
resultado = stats.mannwhitneyu(
    control,
    tratamiento,
    alternative="two-sided"
)

print("Estadístico U:", resultado.statistic)
print("Valor p:", resultado.pvalue)


# Wilcoxon para muestras relacionadas
antes = np.array([10, 12, 11, 13, 12, 14])
despues = np.array([13, 14, 14, 15, 15, 17])

resultado = stats.wilcoxon(antes, despues)

print("Estadístico:", resultado.statistic)
print("Valor p:", resultado.pvalue)


# IMPORTANTE:
#
# Mann-Whitney U no es simplemente un test de comparación
# de medianas. Compara las distribuciones de los grupos.
#
# Wilcoxon analiza las diferencias entre observaciones pareadas.


# ============================================================
# 6. NORMALIDAD: shapiro()
# ============================================================

# Muchas pruebas estadísticas paramétricas requieren
# determinados supuestos sobre la distribución de los datos.
#
# La prueba de Shapiro-Wilk permite evaluar si los datos
# son compatibles con una distribución normal.
#
# Hipótesis nula:
# Los datos proceden de una distribución normal.
#
# Si p < 0.05:
# Se rechaza la hipótesis de normalidad.
#
# Si p >= 0.05:
# No hay evidencia suficiente para rechazar la normalidad.


# Generar datos de ejemplo
np.random.seed(42)
datos = np.random.normal(loc=10, scale=2, size=100)

# Prueba de Shapiro-Wilk
resultado = stats.shapiro(datos)

print("Estadístico:", resultado.statistic)
print("Valor p:", resultado.pvalue)


# IMPORTANTE:
#
# No debemos elegir automáticamente una prueba estadística
# únicamente según el resultado de Shapiro-Wilk.
#
# También debemos considerar:
# - El tamaño de la muestra.
# - La distribución de los datos.
# - Los valores atípicos.
# - El diseño experimental.
# - Los supuestos específicos de cada prueba.


# ============================================================
# 7. CORRELACIONES: pearsonr() Y spearmanr()
# ============================================================

# Las correlaciones permiten estudiar la relación entre
# dos variables.
#
# En bioinformática pueden utilizarse para analizar:
# - Relación entre expresión de dos genes.
# - Relación entre concentración y respuesta.
# - Asociación entre variables experimentales.
#
# Dos métodos muy utilizados son:
#
# Pearson -> Mide la relación lineal entre dos variables.
# Spearman -> Mide la relación monotónica utilizando rangos.


# Datos de ejemplo
concentracion = np.array([1, 2, 3, 4, 5, 6, 7, 8])
respuesta = np.array([2, 3, 5, 4, 7, 8, 9, 11])

# Correlación de Pearson
resultado = stats.pearsonr(concentracion, respuesta)

print("Correlación de Pearson:", resultado.statistic)
print("Valor p:", resultado.pvalue)

# Correlación de Spearman
resultado = stats.spearmanr(concentracion, respuesta)

print("Correlación de Spearman:", resultado.statistic)
print("Valor p:", resultado.pvalue)


# IMPORTANTE:
#
# El coeficiente de correlación oscila entre -1 y 1.
#
#  1  -> Correlación positiva perfecta.
#  0  -> Ausencia de correlación según el método.
# -1  -> Correlación negativa perfecta.
#
# Pearson es adecuado para estudiar relaciones lineales.
# Spearman es útil para relaciones monotónicas que no tienen
# por qué ser lineales.
#
# Correlación no implica causalidad.


# ============================================================
# 8. PRUEBAS PARA VARIABLES CATEGÓRICAS
# ============================================================

# scipy.stats también permite analizar relaciones entre
# variables categóricas.
#
# Dos pruebas habituales son:
#
# chi2_contingency() -> Prueba chi-cuadrado de independencia.
# fisher_exact()    -> Prueba exacta de Fisher.
#
# Se utilizan, por ejemplo, para analizar si existe asociación
# entre dos variables categóricas.


# Tabla de contingencia de ejemplo
#
#                 Responde    No responde
# Control              20            10
# Tratamiento          30             5

tabla = np.array([
    [20, 10],
    [30, 5]
])

# Prueba chi-cuadrado
resultado = stats.chi2_contingency(tabla)

print("Estadístico:", resultado.statistic)
print("Valor p:", resultado.pvalue)

# Prueba exacta de Fisher
resultado = stats.fisher_exact(tabla)

print("Odds ratio:", resultado.statistic)
print("Valor p:", resultado.pvalue)


# IMPORTANTE:
#
# Chi-cuadrado se utiliza para estudiar asociaciones entre
# variables categóricas.
#
# Fisher es especialmente útil cuando tenemos muestras pequeñas
# o frecuencias esperadas reducidas en una tabla 2x2.
#
# La elección depende del diseño y de los supuestos de la prueba.


# ============================================================
# 9. DISTRIBUCIONES DE PROBABILIDAD
# ============================================================

# scipy.stats permite trabajar con diferentes distribuciones
# de probabilidad.
#
# Algunas de las más importantes son:
#
# norm  -> Distribución normal.
# binom -> Distribución binomial.
# poisson -> Distribución de Poisson.
# expon -> Distribución exponencial.
#
# Cada distribución tiene diferentes funciones:
#
# .pdf()  -> Función de densidad de probabilidad.
# .cdf()  -> Probabilidad acumulada.
# .ppf()  -> Cuantil o percentil.
# .rvs()  -> Generar valores aleatorios.


# DISTRIBUCIÓN NORMAL

# loc indica la media.
# scale indica la desviación estándar.

distribucion = stats.norm(loc=10, scale=2)

# Densidad en un punto
print(distribucion.pdf(10))

# Probabilidad de obtener un valor menor o igual que 12
print(distribucion.cdf(12))

# Percentil 95
print(distribucion.ppf(0.95))

# Generar 10 valores aleatorios
print(distribucion.rvs(size=10))


# DISTRIBUCIÓN BINOMIAL

# Se utiliza para modelar el número de éxitos en un número
# fijo de ensayos independientes.
#
# n -> Número de ensayos.
# p -> Probabilidad de éxito en cada ensayo.

distribucion = stats.binom(n=10, p=0.5)

# Probabilidad de obtener exactamente 5 éxitos
print(distribucion.pmf(5))

# Probabilidad de obtener como máximo 5 éxitos
print(distribucion.cdf(5))


# DISTRIBUCIÓN DE POISSON

# Se utiliza para modelar el número de eventos que ocurren
# en un intervalo cuando se cumplen sus supuestos.
#
# mu indica el número medio de eventos esperado.

distribucion = stats.poisson(mu=3)

# Probabilidad de obtener exactamente 2 eventos
print(distribucion.pmf(2))

# Probabilidad de obtener como máximo 2 eventos
print(distribucion.cdf(2))


# ============================================================
# 10. NORMALIZACIÓN: zscore()
# ============================================================

# La función zscore() permite estandarizar los datos.
#
# Transforma los valores para que tengan:
#
# Media aproximadamente igual a 0.
# Desviación estándar aproximadamente igual a 1.
#
# Se utiliza para:
# - Comparar variables con diferentes escalas.
# - Detectar valores alejados de la media.
# - Preparar datos para determinados análisis.
#
# La fórmula es:
#
# z = (x - media) / desviación estándar


datos = np.array([10, 12, 14, 16, 18, 20])

# Estandarizar los datos
datos_z = stats.zscore(datos)

print(datos_z)

# axis permite indicar el eje sobre el que se realiza
# la estandarización cuando trabajamos con matrices.
#
# axis=0 -> Estandariza cada columna.
# axis=1 -> Estandariza cada fila.


# ============================================================
# 11. SCIPY.SPATIAL: DISTANCIAS ENTRE MUESTRAS
# ============================================================

# scipy.spatial contiene herramientas para trabajar con
# distancias y relaciones espaciales.
#
# En bioinformática es especialmente útil para:
# - Comparar muestras biológicas.
# - Calcular distancias entre perfiles de expresión génica.
# - Analizar similitudes entre secuencias representadas
#   mediante características numéricas.
# - Preparar datos para análisis de clustering.


# DATOS DE EJEMPLO
#
# Cada fila representa una muestra.
# Cada columna representa una variable o característica.

muestras = np.array([
    [1, 2, 3],
    [2, 3, 4],
    [8, 9, 10]
])


# DISTANCIA EUCLIDIANA ENTRE DOS MUESTRAS

# Calcula la distancia entre dos vectores.
#
# Por ejemplo, entre la primera y la segunda muestra.

distancia = np.linalg.norm(muestras[0] - muestras[1])

print(distancia)


# DISTANCIAS ENTRE TODAS LAS PAREJAS: pdist()

# pdist() calcula las distancias entre todas las parejas
# de filas de una matriz.
#
# El resultado es un vector con las distancias calculadas.

distancias = pdist(muestras, metric="euclidean")

print(distancias)


# CONVERTIR A MATRIZ: squareform()

# squareform() transforma el vector de distancias en una
# matriz cuadrada.
#
# Cada elemento representa la distancia entre dos muestras.

matriz_distancias = squareform(distancias)

print(matriz_distancias)


# DISTANCIAS ENTRE DOS CONJUNTOS: cdist()

# cdist() calcula las distancias entre todas las filas
# de dos matrices diferentes.

grupo_a = np.array([
    [1, 2],
    [3, 4]
])

grupo_b = np.array([
    [5, 6],
    [7, 8]
])

distancias = cdist(grupo_a, grupo_b, metric="euclidean")

print(distancias)


# IMPORTANTE:
#
# metric permite elegir el tipo de distancia.
#
# Algunas opciones:
#
# "euclidean" -> Distancia euclidiana.
# "cityblock" -> Distancia Manhattan.
# "cosine"    -> Distancia basada en el coseno.
#
# La elección de la distancia depende del tipo de datos
# y del análisis que queramos realizar.


# ============================================================
# 12. SCIPY.OPTIMIZE: AJUSTE DE MODELOS
# ============================================================

# scipy.optimize contiene funciones para resolver problemas
# de optimización matemática.
#
# Una de sus aplicaciones más habituales es ajustar una función
# matemática a datos experimentales.
#
# Por ejemplo:
# - Ajustar curvas de crecimiento.
# - Estimar parámetros de modelos.
# - Ajustar curvas de concentración-respuesta.
#
# curve_fit() permite encontrar los parámetros de una función
# que mejor se ajustan a los datos.


# DATOS DE EJEMPLO
tiempo = np.array([0, 1, 2, 3, 4, 5])
concentracion = np.array([2, 5, 8, 10, 11, 12])


# Definir el modelo matemático
#
# En este caso utilizamos una función de crecimiento
# exponencial con saturación.
#
# a -> Valor máximo aproximado.
# b -> Velocidad de crecimiento.
# c -> Valor inicial.

def modelo(x, a, b, c):
    return a * (1 - np.exp(-b * x)) + c


# Ajustar el modelo a los datos
parametros, covarianza = curve_fit(
    modelo,
    tiempo,
    concentracion,
    p0=[12, 0.5, 2]
)

print("Parámetros estimados:", parametros)

# parametros contiene los valores estimados de a, b y c.
#
# covarianza contiene información sobre la incertidumbre
# de los parámetros estimados.


# ============================================================
# 13. SCIPY.SPARSE: MATRICES DISPERSAS
# ============================================================

# En bioinformática es habitual trabajar con matrices muy grandes
# que contienen muchos valores iguales a cero.
#
# Por ejemplo:
# - Matrices de expresión génica.
# - Matrices de células y genes.
# - Matrices de datos de alta dimensionalidad.
#
# Una matriz dispersa (sparse matrix) permite almacenar
# principalmente los valores diferentes de cero.
#
# Esto reduce el consumo de memoria cuando la matriz
# contiene muchos ceros.


# Crear una matriz con muchos ceros
matriz = np.array([
    [0, 0, 3],
    [0, 0, 0],
    [5, 0, 0]
])

# Convertir a formato disperso CSR
matriz_sparse = sparse.csr_matrix(matriz)

print(matriz_sparse)

# Número de elementos diferentes de cero
print(matriz_sparse.nnz)

# Convertir de nuevo a una matriz normal de NumPy
matriz_normal = matriz_sparse.toarray()

print(matriz_normal)


# IMPORTANTE:
#
# CSR es un formato eficiente para operaciones por filas
# y operaciones matemáticas con matrices dispersas.
#
# No conviene convertir matrices enormes a arrays normales
# si precisamente queremos ahorrar memoria.


# ============================================================
# 14. RESUMEN DE LAS FUNCIONES MÁS IMPORTANTES
# ============================================================

# SCIPY.STATS
#
# stats.describe()        -> Resumen estadístico.
# stats.sem()             -> Error estándar de la media.
# stats.ttest_ind()       -> t-test para grupos independientes.
# stats.ttest_rel()       -> t-test para grupos relacionados.
# stats.mannwhitneyu()    -> Comparación no paramétrica independiente.
# stats.wilcoxon()        -> Comparación no paramétrica relacionada.
# stats.shapiro()         -> Prueba de normalidad.
# stats.pearsonr()        -> Correlación de Pearson.
# stats.spearmanr()       -> Correlación de Spearman.
# stats.chi2_contingency() -> Prueba chi-cuadrado.
# stats.fisher_exact()    -> Prueba exacta de Fisher.
# stats.zscore()          -> Estandarización de datos.
#
#
# DISTRIBUCIONES
#
# stats.norm()            -> Distribución normal.
# stats.binom()           -> Distribución binomial.
# stats.poisson()         -> Distribución de Poisson.
# stats.expon()           -> Distribución exponencial.
#
#
# SCIPY.SPATIAL
#
# pdist()                 -> Distancias entre parejas de muestras.
# squareform()            -> Convertir distancias en matriz.
# cdist()                 -> Distancias entre dos conjuntos.
#
#
# SCIPY.OPTIMIZE
#
# curve_fit()             -> Ajustar funciones a datos.
#
#
# SCIPY.SPARSE
#
# sparse.csr_matrix()     -> Crear matrices dispersas.
# .toarray()              -> Convertir a matriz normal.
# .nnz                    -> Número de elementos no nulos.
