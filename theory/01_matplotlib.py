
# ============================================================
# MATPLOTLIB
# ============================================================

# Matplotlib es una librería de Python que permite representar
# datos mediante gráficos.
#
# En bioinformática y bioestadística se utiliza principalmente
# para visualizar distribuciones, comparar grupos, estudiar
# relaciones entre variables y representar matrices de datos.
#
# Su módulo más utilizado es pyplot, que permite crear gráficos
# de una forma sencilla.


import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# 1. CONCEPTOS BÁSICOS: FIGURE Y AXES
# ============================================================

# Antes de crear gráficos, es importante entender dos conceptos:
#
# FIGURE: es la figura completa, es decir, el espacio donde
# se encuentran los gráficos.
#
# AXES: es cada uno de los gráficos que contiene la figura.
#
# Una Figure puede contener uno o varios Axes.
#
# La forma más recomendable de crear un gráfico es utilizando:
#
# fig, ax = plt.subplots()
#
# fig representa la figura completa.
# ax representa el gráfico donde dibujaremos los datos.


# Crear una figura con un único gráfico
fig, ax = plt.subplots()

# Datos de ejemplo
tiempo = [0, 1, 2, 3, 4]
concentracion = [10, 15, 20, 18, 25]

# Representar los datos
ax.plot(tiempo, concentracion)

# Mostrar el gráfico
plt.show()


# ============================================================
# 2. GRÁFICOS DE LÍNEAS: plot()
# ============================================================

# Se utilizan para representar la evolución de una variable
# a lo largo del tiempo o de otra variable continua.
#
# Son especialmente útiles para:
# - Evolución de la expresión génica.
# - Curvas de crecimiento celular.
# - Evolución de concentraciones.
# - Experimentos con medidas temporales.


# Datos de ejemplo
tiempo = [0, 1, 2, 3, 4, 5]
expresion = [2, 4, 7, 9, 8, 12]

fig, ax = plt.subplots()

# Crear gráfico de líneas
ax.plot(tiempo, expresion)

# Añadir título y nombres de los ejes
ax.set_title("Evolución de la expresión génica")
ax.set_xlabel("Tiempo (horas)")
ax.set_ylabel("Expresión relativa")

plt.show()


# PERSONALIZACIÓN DEL GRÁFICO

fig, ax = plt.subplots()

# color: color de la línea.
# linestyle: estilo de la línea.
# linewidth: grosor de la línea.
# marker: símbolo que representa cada observación.
# markersize: tamaño de los símbolos.
#
# Algunos valores habituales:
# linestyle="-"  -> línea continua.
# linestyle="--" -> línea discontinua.
# marker="o"     -> círculos.
# marker="s"     -> cuadrados.
# marker="^"     -> triángulos.

ax.plot(
    tiempo,
    expresion,
    color="blue",
    linestyle="--",
    linewidth=2,
    marker="o",
    markersize=6
)

ax.set_title("Evolución de la expresión génica")
ax.set_xlabel("Tiempo (horas)")
ax.set_ylabel("Expresión relativa")

plt.show()


# ============================================================
# 3. GRÁFICOS DE DISPERSIÓN: scatter()
# ============================================================

# Se utilizan para representar la relación entre dos variables.
#
# Cada punto representa una observación.
#
# Son especialmente útiles para:
# - Estudiar correlaciones.
# - Analizar relaciones entre variables.
# - Detectar valores atípicos (outliers).
# - Comparar características de muestras biológicas.


# Datos de ejemplo
concentracion = [1, 2, 3, 4, 5, 6, 7, 8]
respuesta = [2, 3, 5, 4, 7, 8, 9, 11]

fig, ax = plt.subplots()

# Crear gráfico de dispersión
ax.scatter(concentracion, respuesta)

ax.set_title("Relación entre concentración y respuesta")
ax.set_xlabel("Concentración")
ax.set_ylabel("Respuesta biológica")

plt.show()


# PERSONALIZACIÓN

fig, ax = plt.subplots()

# s: tamaño de los puntos.
# alpha: transparencia (0 = transparente, 1 = opaco).
# color: color de los puntos.

ax.scatter(
    concentracion,
    respuesta,
    s=60,
    alpha=0.7,
    color="green"
)

ax.set_title("Relación entre concentración y respuesta")
ax.set_xlabel("Concentración")
ax.set_ylabel("Respuesta biológica")

plt.show()


# ============================================================
# 4. HISTOGRAMAS: hist()
# ============================================================

# Se utilizan para representar la distribución de una variable.
#
# Agrupan los valores en intervalos (bins) y muestran cuántas
# observaciones hay en cada intervalo.
#
# Son especialmente útiles para:
# - Analizar distribuciones de datos.
# - Examinar resultados experimentales.
# - Detectar asimetrías.
# - Identificar posibles valores extremos.
#
# bins indica el número de intervalos.
#
# density=True normaliza el histograma para representar
# una densidad de probabilidad en lugar de frecuencias.


# Generar datos de ejemplo
np.random.seed(42)
datos = np.random.normal(loc=50, scale=10, size=1000)

fig, ax = plt.subplots()

# Crear histograma
ax.hist(datos, bins=20)

ax.set_title("Distribución de los datos")
ax.set_xlabel("Valor")
ax.set_ylabel("Frecuencia")

plt.show()


# Histograma normalizado
fig, ax = plt.subplots()

ax.hist(datos, bins=20, density=True)

ax.set_title("Distribución normalizada")
ax.set_xlabel("Valor")
ax.set_ylabel("Densidad")

plt.show()


# ============================================================
# 5. DIAGRAMAS DE CAJAS: boxplot()
# ============================================================

# Se utilizan para comparar la distribución de una variable
# entre diferentes grupos.
#
# Son especialmente útiles para:
# - Comparar grupos control y tratamiento.
# - Analizar diferencias entre condiciones experimentales.
# - Identificar valores atípicos.
#
# El diagrama representa:
#
# Mediana: línea central de la caja.
# Cuartil 1: límite inferior de la caja.
# Cuartil 3: límite superior de la caja.
# Bigotes: extensión de los datos no considerados atípicos.
# Outliers: valores que quedan fuera de los bigotes.


# Datos de ejemplo
control = np.random.normal(10, 2, 100)
tratamiento = np.random.normal(14, 3, 100)

fig, ax = plt.subplots()

# Comparar dos grupos
ax.boxplot([control, tratamiento])

# Añadir nombres a los grupos
ax.set_xticks([1, 2])
ax.set_xticklabels(["Control", "Tratamiento"])

ax.set_title("Comparación entre grupos")
ax.set_ylabel("Respuesta experimental")

plt.show()


# ============================================================
# 6. GRÁFICOS DE BARRAS: bar()
# ============================================================

# Se utilizan para comparar valores entre diferentes categorías.
#
# Son especialmente útiles para:
# - Comparar medias entre grupos.
# - Mostrar porcentajes.
# - Representar resultados de diferentes tratamientos.


# Datos de ejemplo
grupos = ["Control", "Tratamiento A", "Tratamiento B"]
medias = [10, 15, 18]

fig, ax = plt.subplots()

# Crear gráfico de barras
ax.bar(grupos, medias)

ax.set_title("Comparación de medias")
ax.set_xlabel("Grupo")
ax.set_ylabel("Media")

plt.show()


# ============================================================
# 7. REPRESENTAR VARIAS SERIES EN UN MISMO GRÁFICO
# ============================================================

# Podemos representar diferentes grupos experimentales
# dentro de un mismo gráfico.
#
# label permite asignar un nombre a cada serie.
# ax.legend() muestra la leyenda con los nombres.


tiempo = [0, 1, 2, 3, 4, 5]

control = [2, 3, 4, 5, 5, 6]
tratamiento = [2, 4, 6, 8, 10, 12]

fig, ax = plt.subplots()

ax.plot(tiempo, control, label="Control")
ax.plot(tiempo, tratamiento, label="Tratamiento")

ax.set_title("Evolución de los grupos experimentales")
ax.set_xlabel("Tiempo")
ax.set_ylabel("Respuesta")

# Mostrar leyenda
ax.legend()

plt.show()


# ============================================================
# 8. SUBGRÁFICOS: subplots()
# ============================================================

# Permiten representar varios gráficos dentro de una misma figura.
#
# Son útiles para comparar diferentes variables o resultados
# experimentales sin tener que crear figuras independientes.
#
# plt.subplots(filas, columnas) permite indicar la distribución
# de los gráficos.
#
# axs contiene los diferentes objetos Axes.
#
# Cuando hay varios gráficos, podemos acceder a ellos mediante:
# axs[0], axs[1], etc.


# Crear una figura con 1 fila y 2 columnas
fig, axs = plt.subplots(1, 2, figsize=(10, 4))

# Primer gráfico
axs[0].hist(control, bins=10)
axs[0].set_title("Grupo control")
axs[0].set_xlabel("Valor")
axs[0].set_ylabel("Frecuencia")

# Segundo gráfico
axs[1].hist(tratamiento, bins=10)
axs[1].set_title("Grupo tratamiento")
axs[1].set_xlabel("Valor")
axs[1].set_ylabel("Frecuencia")

# Ajustar automáticamente los espacios
plt.tight_layout()

plt.show()


# ============================================================
# 9. PERSONALIZACIÓN DE LOS GRÁFICOS
# ============================================================

# Existen diferentes funciones para modificar la apariencia
# y facilitar la interpretación de los gráficos.


fig, ax = plt.subplots()

ax.plot(tiempo, tratamiento, marker="o")

# Título
ax.set_title("Evolución experimental")

# Nombre de los ejes
ax.set_xlabel("Tiempo")
ax.set_ylabel("Respuesta")

# Límites de los ejes
ax.set_xlim(0, 5)
ax.set_ylim(0, 15)

# Mostrar una cuadrícula
ax.grid(True)

plt.show()


# ============================================================
# 10. BARRAS DE ERROR: errorbar()
# ============================================================

# Se utilizan para representar una medida junto con su
# incertidumbre o variabilidad.
#
# Son especialmente útiles para mostrar:
# - Media y desviación estándar (SD).
# - Media y error estándar (SEM).
# - Intervalos de confianza.
#
# yerr indica el tamaño del error en el eje Y.
#
# Es importante distinguir entre SD, SEM e intervalos
# de confianza: representan conceptos estadísticos diferentes.


# Datos de ejemplo
grupos = ["Control", "Tratamiento"]
medias = [10, 15]
desviaciones = [2, 3]

fig, ax = plt.subplots()

ax.errorbar(
    grupos,
    medias,
    yerr=desviaciones,
    fmt="o",
    capsize=5
)

ax.set_title("Media y desviación estándar")
ax.set_ylabel("Respuesta experimental")

plt.show()


# ============================================================
# 11. MAPAS DE CALOR: imshow()
# ============================================================

# Se utilizan para representar matrices de datos mediante colores.
#
# Son especialmente útiles en bioinformática para:
# - Representar matrices de correlación.
# - Visualizar niveles de expresión génica.
# - Comparar similitudes entre muestras.
# - Representar matrices de distancias.


# Crear una matriz de ejemplo
matriz = np.random.rand(5, 5)

fig, ax = plt.subplots()

# Representar la matriz
imagen = ax.imshow(matriz, cmap="viridis")

# Añadir barra de colores
fig.colorbar(imagen, ax=ax)

ax.set_title("Mapa de calor")

plt.show()


# ============================================================
# 12. GUARDAR GRÁFICOS: savefig()
# ============================================================

# Permite guardar una figura en un archivo.
#
# Se utiliza para guardar resultados y generar figuras
# para informes, trabajos científicos o publicaciones.
#
# Algunos formatos habituales:
# .png -> imagen.
# .jpg -> imagen comprimida.
# .pdf -> documento vectorial.
# .svg -> imagen vectorial.
#
# dpi controla la resolución de la imagen.
# bbox_inches="tight" ajusta los márgenes de la figura.


fig, ax = plt.subplots()

ax.plot(tiempo, tratamiento)
ax.set_title("Evolución experimental")

# Guardar la figura
# fig.savefig("grafico.png", dpi=300, bbox_inches="tight")

plt.show()


# ============================================================
# 13. CERRAR FIGURAS: close()
# ============================================================

# Cuando trabajamos con muchos gráficos, es recomendable
# cerrar las figuras que ya no necesitamos.
#
# Esto ayuda a liberar memoria y evita acumular figuras abiertas.


plt.close(fig)

# También podemos cerrar todas las figuras abiertas:
# plt.close("all")


# ============================================================
# 14. RESUMEN DE LAS FUNCIONES MÁS IMPORTANTES
# ============================================================

# CREAR FIGURAS
#
# plt.subplots() -> Crear una figura y uno o varios gráficos.
#
#
# REPRESENTAR DATOS
#
# ax.plot()      -> Gráfico de líneas.
# ax.scatter()   -> Gráfico de dispersión.
# ax.hist()      -> Histograma.
# ax.boxplot()   -> Diagrama de cajas.
# ax.bar()       -> Gráfico de barras.
# ax.errorbar()  -> Gráfico con barras de error.
# ax.imshow()    -> Representar matrices mediante colores.
#
#
# PERSONALIZAR
#
# ax.set_title()       -> Añadir título.
# ax.set_xlabel()      -> Nombre del eje X.
# ax.set_ylabel()      -> Nombre del eje Y.
# ax.set_xlim()        -> Límites del eje X.
# ax.set_ylim()        -> Límites del eje Y.
# ax.legend()          -> Mostrar leyenda.
# ax.grid()            -> Mostrar cuadrícula.
# plt.tight_layout()   -> Ajustar espacios entre gráficos.
#
#
# GUARDAR Y CERRAR
#
# fig.savefig()  -> Guardar una figura.
# plt.show()     -> Mostrar los gráficos.
# plt.close()    -> Cerrar una figura.
