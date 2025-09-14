def decimal_a_binario(n):
    if n == 0:
        return "0"
    binario = ""
    while n > 0:
        binario = str(n % 2) + binario
        n //= 2
    return binario

num = int(input("Ingrese un número decimal: "))
print("Número en binario:", decimal_a_binario(num))
