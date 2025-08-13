import time

# 1. Ejercicios de complejidad algorítmica

# O(n)
for i in range(100):
    print(i)

# O(log n)
n = 100
while n > 1:
    n //= 2
    print(n)

# O(1)
print("Hello, World!")

# 2. Comparación de búsquedas lineal y binaria

print("\nComparación de búsquedas con 1,000,000 elementos")

# Generar lista de ejemplo
lista = list(range(1, 1_000_001))
clave = 999_999

# Búsqueda lineal (O(n))
inicio_tiempo = time.perf_counter()
posicion_lineal = -1
for i in range(len(lista)):
    if lista[i] == clave:
        posicion_lineal = i
        break
fin_tiempo = time.perf_counter()
tiempo_lineal = fin_tiempo - inicio_tiempo

print("\nBúsqueda lineal:")
print("Posición encontrada:", posicion_lineal)
print(f"Tiempo de ejecución: {tiempo_lineal:.6f} segundos")

# Búsqueda binaria (O(log n))
inicio_tiempo = time.perf_counter()
izquierda, derecha = 0, len(lista) - 1
posicion_binaria = -1

while izquierda <= derecha:
    medio = (izquierda + derecha) // 2
    if lista[medio] == clave:
        posicion_binaria = medio
        break
    elif lista[medio] < clave:
        izquierda = medio + 1
    else:
        derecha = medio - 1
fin_tiempo = time.perf_counter()
tiempo_binaria = fin_tiempo - inicio_tiempo

print("\nBúsqueda binaria:")
print("Posición encontrada:", posicion_binaria)
print(f"Tiempo de ejecución: {tiempo_binaria:.6f} segundos")

# Conclusión:
# - Búsqueda lineal (O(n)): revisa todos los elementos en el peor caso.
# - Búsqueda binaria (O(log n)): reduce el espacio de búsqueda a la mitad en cada paso.
# - Para 1,000,000 elementos, la binaria es muchísimo más rápida si la lista está ordenada.

# 3. Ordenamiento de funciones

