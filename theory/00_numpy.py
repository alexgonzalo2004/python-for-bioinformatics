# ============================================================
# NUMPY
# ============================================================




# 1. Importar
import numpy as np 



# 2. Dada una lista, crear un arreglo o matriz (ndarray)
lista = [31, 28, 29, 19]
arr = np.array(lista)
print(arr)



# 3.  Dada una lista bidimensional, crear un arreglo
lista_2d = [[2,3,4],
            [3,4,5],
            [3,4,5],
            [3,4,5]]
arr = np.array(lista_2d)
print(arr)



# 4. Ver propiedades de los arreglos
print(arr.shape) # Obtener la forma del ndarray
print(arr.ndim) # Ver cantidad de dimensiones del ndarray
print(arr.dtype) # Ver tipo de los datos en el ndarray + bits
print(arr.size) # Cantidad total de datos en el ndarray



# 5. Cambio tipos de tipos de datos
arr = np.array(lista_2d, dtype = np.int16) #Por defecto sería "int64"
print(arr.dtype)
# ¿Diferencia entre enteros de 16, 32 y 64 bits?
# int32 = Integer(-2 147 483 648 to 2 147 483 647) = Puede guardar datos entre -2B y +2B
# int16 = Integer(-32 768 to 32 767)
# int64 = Integer(-9 223 372 036 854 775 808 to 9 223 372 036 854 775 807)



# 6. Crear matrices vacías
arr = np.zeros((3,2))
print(arr)
arr = np.ones((3,3))
print(arr)
arr = np.empty((2,4)) #Se usa poco, se muestra como curiosidad. Muestra números lo más cercanos a 0 con la memoria como límite
print(arr) 



# 7. Crear ndarray en formato secuencia # ¡MUY IMPORTANTE! #
arr = np.arange(10)
print(arr)
arr = np.arange(10).reshape(2,5) # 2 dimensiones
print(arr)
arr = np.arange(10,21,2) # arange pero de [10,20] de 2 en 2
print(arr)



# 8. Función np.linspace() # ¡MUY IMPORTANTE! Uso en REGRESIONES LINEALES # 
arr = np.linspace(10,20,50) # Devuelve 50 números divididos equitativamente entre el 10 y el 20
print(arr)



#9. Linspace aplicado en trigonometría
from numpy import pi
rad = np.linspace(0, 2*pi, 100) #Crea un ndarray con 100 números entre 0 y 2π
print(rad)

seno = np.sin(rad) # Obtiene los valores de seno y coseno en los puntos del array anterior
coseno = np.cos(rad)

#Graficar un círculo con los datos de seno y coseno
import matplotlib.pyplot as plt
plt.plot(seno,coseno)
plt.show()



# 10. Operaciones con arrays
a = np.linspace(10,20,6)
b = np.linspace(5,25,6)
print(a,b)

print(a + b) #Suma cada valora respectivo de los 2 arrays

c = np.concatenate((a,b)) # Se usa frecuentemente
print(c)

c.sort() # Ordena de menor a mayor
print(c[::-1]) # Ordena de mayor a menor



# 11. Generar números aleatorios

# rg.random para generar ndarray de 100 números aleatorios entre el 0 y el 1
rg = np.random.default_rng(2) # 2 = semilla default: pese a ser aleatorio, esta semillar dará siempre el mismo resultado
# La semilla es importante para la REPRODUCIBILIDAD
aleatorio = rg.random(1000) 
print(aleatorio)
plt.hist(aleatorio, bins = 100)
plt.show() # Seed = 2 dará siempre el mismo gráfico

# rg.normal para generar valores aleatorios que sigan una distribución normal
normal = rg.normal(10,5,100000) # mean = 10; sd = 5; 100 000 valores aleatorios
print(normal)
plt.hist(normal, bins = 1000)
plt.show()

# rg.integers para generar aleatorios entre 0 y 20. 
# No muy usada
enteros = rg.integers(21, size = 2000)
print(enteros)
plt.hist(enteros)
plt.show()

# rg.choice para elegir números aleatorios SIN REPETIR
# No muy común pero función bonita
arr = rg.choice(26, size = 10, replace = False) # 10 números aleatorios SIN REPETIR entre el 0 y el 25
print(arr)



# 12. FUNCIONES ESTADÍSTICAS

estadisticos = rg.integers(20,size = 8)
print(estadisticos)
print(estadisticos.min())
print(estadisticos.max())
print(estadisticos.mean())
print(estadisticos.std())
print(estadisticos.sum())

estadisticos_2d = rg.integers(20,size = (5,4))
print(estadisticos_2d)
print(estadisticos_2d.min(axis = 0)) # axis = 0 = Trabajar con columnas
print(estadisticos_2d.max(axis = 1)) # axis = 1 = Trabajar con filas
# axis = 0 o 1 <- ¡MUY IMPORTANTE!



# 13. FILTROS para nuestros arrays

# Obtener los valores menores a 12
print(estadisticos_2d < 12)
print(estadisticos_2d[estadisticos_2d < 12])



# 14. Unir arrays vertical y horizontalmente
# Poco común, no se usa mucho 

np1 = rg.integers(20,size=(3,3))
np2 = rg.integers(20,size=(3,3))
print(np1,"\\n\\n",np2)

print(np.vstack((np1,np2))) # v = Vertical
print(np.hstack((np1,np2))) # h = Horizontal



# 15. Selección de datos dentro de los arrays
# "¡LO MEJOR PARA EL FINAL!" 
# LO MÁS IMPORTANTE

enteros = rg.integers(20, size = 10)
print(enteros)

print(enteros[0:6]) # Selecciona primeros 6 valores del array
print(enteros[0:6:2]) # Selecciona valores en la posición 0 a 5 de 2 en 2: posición 0, 2 y 4.
print(enteros[::2]) # Sin importar posición de inicio o final, coge todos los valores en índice par que haya en el array
print(enteros[::2]) # → índices 0, 2, 4, 6...
print(enteros[1::2]) # → índices 1, 3, 5, 7...

enteros_2d = rg.integers(20, size = (8, 5))
print(enteros_2d)

print(enteros_2d[1,3]) # Selecciona el 4o valor en la 2a fila
print(enteros_2d[3:6,1]) # Selecciona el 2o valor en la 4a, 5a y 6a fila
print(enteros_2d[4:7,0:2]) # Selecciona los dos primeros valores en la 5a, 6a y 7a fila



### EXTRA (PECs Máster) ###
# np.loadtxt() Lee un fichero determinado de forma que se puede asignar sus valores a una variable
# np.linalg.norm() Calcula la norma de un vector (su longitud o magnitud) = |v2|
# np.dot() Calcula el producto escalar entre dos vectores = v1 · v2; o bien multiplica matrices de distintas dimensiones
# np.arccos() Calcula el arco coseno de un valor.
# np.degrees() Convierte un ángulo de radianes a grados
# np.transpose() Hace la matriz transpuesta del array. Transpuesta = valores filas <- valores columnas (y al revés)

# np.unique() Valores únicos: valores sin repetir
# np.unique(..., return_counts=True) Frecuencia de cada valor
# np.argmax() Índice del valor máximo
# np.absolute() Diferencia absoluta (= np.abs())
# np.argmin() Índice del valor mínimo
# arr.flatten() Convertir matriz en vector
# np.where(arr == x) Todos los índices donde se cumple una condición
# for index, numb in enumerate(Z): Por cada valor de Z, se saca 1o su índice y luego su valor.
# np.meshgrid(X, Y) Se crea un array 2d con los valores de X e Y
