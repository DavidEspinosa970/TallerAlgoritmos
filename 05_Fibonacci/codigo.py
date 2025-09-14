def fibonacci_iterativo(n):
    a, b = 0, 1
    resultado = []
    for _ in range(n):
        resultado.append(a)
        a, b = b, a + b
    return resultado

n = int(input("¿Cuántos números de Fibonacci quieres generar?: "))
serie = fibonacci_iterativo(n)
print("Serie de Fibonacci:", serie)
