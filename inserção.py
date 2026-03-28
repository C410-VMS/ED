def insertion_sort(vetor):
    for i in range(1, len(vetor)):
        chave = vetor[i]
        j = i - 1
        while j >= 0 and chave > vetor[j]:
            vetor[j+1] = vetor[j]
            j -= 1 
        vetor[j+1] = chave
    return vetor 

vetor = [10, 6, 9, 40, 20, 23, 43, 36, 15, 29]
print(insertion_sort(vetor))