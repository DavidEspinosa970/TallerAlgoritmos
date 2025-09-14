def busqueda_binaria(arr, objetivo):
    izquierda = 0
    derecha = len(arr) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return -1

# Interfaz
entrada = input("Ingrese una lista de números ordenados (separados por espacios): ")
lista = [int(x) for x in entrada.split()]
objetivo = int(input("¿Qué número desea buscar?: "))

resultado = busqueda_binaria(lista, objetivo)

if resultado != -1:
    print(f"✅ El número {objetivo} se encuentra en la posición {resultado}.")
else:
    print("❌ El número no se encuentra en la lista.")
