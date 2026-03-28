def selection_sort(vetor):
    n = len(vetor)

    for i in range(n):
        min_index = i
        for j in range(i+1, n):
            if vetor[j] < vetor[min_index]:
                min_index = j
        if(i != min_index):
            vetor[i], vetor[min_index] = vetor[min_index], vetor[i]
    return vetor

vetor = [10, 6, 9, 40, 20, 23, 43, 36, 15, 29]
print(selection_sort(vetor))