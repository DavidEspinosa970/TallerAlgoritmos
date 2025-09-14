def mcd(a, b):
    while b:
        a, b = b, a % b
    return a

# Prueba interactiva
a = int(input("Ingrese el primer número: "))
b = int(input("Ingrese el segundo número: "))
print(f"El MCD de {a} y {b} es: {mcd(a, b)}")
