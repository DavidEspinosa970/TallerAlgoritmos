import os

# Lista de carpetas y nombres
algoritmos = {
    "1": "01_Euclides_MCD",
    "2": "02_Criba_Eratostenes",
    "3": "03_Seleccion_Sort",
    "4": "04_Busqueda_Binaria",
    "5": "05_Fibonacci",
    "6": "06_Palindromos",
    "7": "07_Decimal_Binario",
    "8": "08_Numeros_Armstrong"
}

def mostrar_menu():
    print("=== Menú Taller de Algoritmos ===")
    for key, value in algoritmos.items():
        print(f"{key}. {value.replace('_', ' ')}")
    print("0. Salir")

def submenu(algoritmo):
    while True:
        print(f"\n📘 {algoritmo.replace('_', ' ')}")
        print("1. Ver historia")
        print("2. Ejecutar código")
        print("3. Ver explicación")
        print("0. Volver al menú principal")

        eleccion = input("Elija una opción: ")
        ruta = os.path.join(algoritmo)

        if eleccion == "1":
            mostrar_archivo(os.path.join(ruta, "historia.txt"))
        elif eleccion == "2":
            ejecutar_codigo(os.path.join(ruta, "codigo.py"))
        elif eleccion == "3":
            mostrar_archivo(os.path.join(ruta, "explicacion.txt"))
        elif eleccion == "0":
            break
        else:
            print("❌ Opción inválida.")

def mostrar_archivo(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            print("\n" + archivo.read())
    except FileNotFoundError:
        print("⚠️ Archivo no encontrado:", ruta)

def ejecutar_codigo(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            codigo = archivo.read()
            print("\n📌 Ejecutando código...\n")
            exec(codigo, {})
    except FileNotFoundError:
        print("⚠️ Archivo de código no encontrado:", ruta)
    except Exception as e:
        print("⚠️ Error al ejecutar el código:", e)

# Programa principal
if __name__ == "__main__":
    while True:
        mostrar_menu()
        opcion = input("Seleccione un algoritmo (0 para salir): ")

        if opcion == "0":
            print("👋 ¡Hasta luego!")
            break
        elif opcion in algoritmos:
            carpeta = algoritmos[opcion]
            submenu(carpeta)
        else:
            print("❌ Opción inválida.")
