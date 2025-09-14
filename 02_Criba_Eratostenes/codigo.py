def criba_eratostenes(limite):
    primos = [True] * (limite + 1)
    primos[0:2] = [False, False]  # 0 y 1 no son primos

    for i in range(2, int(limite**0.5) + 1):
        if primos[i]:
            for j in range(i*i, limite+1, i):
                primos[j] = False

    return [i for i, es_primo in enumerate(primos) if es_primo]

# Interfaz simple
n = int(input("Mostrar números primos hasta: "))
print("Primos encontrados:", criba_eratostenes(n))
