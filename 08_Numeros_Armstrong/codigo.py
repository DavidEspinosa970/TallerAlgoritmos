def es_armstrong(n):
    digitos = list(map(int, str(n)))
    potencia = len(digitos)
    suma = sum(d ** potencia for d in digitos)
    return suma == n

num = int(input("Ingrese un número para verificar si es Armstrong: "))
if es_armstrong(num):
    print(f"✅ {num} es un número Armstrong.")
else:
    print(f"❌ {num} no es un número Armstrong.")
