def bubble_sort(vetor):
    n = len(vetor)

    for i in range(n):
        troca = False
        for j in range(0, n-i-1):
            if vetor[j] > vetor[j+1]:
                vetor[j], vetor[j+1] = vetor[j+1], vetor[j]
                troca = True
        if not troca:
            break
    return vetor

vetor = [10, 6, 9, 40, 20, 23, 43, 36, 15, 29]
print(bubble_sort(vetor))