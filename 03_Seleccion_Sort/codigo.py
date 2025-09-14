def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

# Interfaz de usuario
entrada = input("Ingrese una lista de números separados por espacios: ")
lista = [int(x) for x in entrada.split()]
ordenada = selection_sort(lista)
print("Lista ordenada:", ordenada)
