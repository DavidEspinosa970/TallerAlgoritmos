def es_palindromo(s):
    izquierda, derecha = 0, len(s) - 1
    while izquierda < derecha:
        if s[izquierda] != s[derecha]:
            return False
        izquierda += 1
        derecha -= 1
    return True

texto = input("Ingrese un texto para verificar si es palíndromo: ").replace(" ", "").lower()
if es_palindromo(texto):
    print("✅ Es un palíndromo.")
else:
    print("❌ No es un palíndromo.")
