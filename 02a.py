def bubble_sort(lista):

    n = len(lista)

    for i in range(n):
        troca = False

        for j in range(0, n - i - 1):

            if lista[j] > lista[j + 1]:

                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                troca = True

        if not troca:
            break

    return lista

def selection_sort(lista):

    n = len(lista)

    for i in range(n):

        menor_num = i

        for j in range(i+1,n):

            if lista[j] < lista[menor_num]:

                menor_num = j

        if (menor_num != i):

            lista[i], lista[menor_num] = lista[menor_num], lista[i]

    return lista

def insertion_sort(lista):

    for i in range(1, len(lista)):

        chave = lista[i]
        j = i - 1

        while j >= 0 and chave < lista[j]:

            lista[j+1] = lista[j]
            j -= 1 

        lista[j+1] = chave

    return lista

vetor = [42, 17, 8, 99, 23, 56, 12, 75, 3, 64, 28, 91, 5, 37, 80, 14, 60, 1, 50, 33]

print("\nAntes:", vetor)
print(f"Depois: {bubble_sort(vetor.copy())}")

print("\nAntes:", vetor)
print(f"Depois: {selection_sort(vetor.copy())}")

print("\nAntes:", vetor)
print(f"Depois: {insertion_sort(vetor.copy())}")