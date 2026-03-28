def busca_bin_recursiva(lista:list, alvo, inicio = 0, fim = None):

    if fim is None:
        fim = len(lista) - 1
    
    if inicio > fim:
        return "Não econtrado"
    
    meio = (inicio + fim) // 2
    mosca = lista[meio]

    if alvo == mosca:
        return f"Econtrado na posição {meio}"
    
    elif alvo > mosca:
        return busca_bin_recursiva(lista, alvo, meio + 1, fim)
    
    else:
        return busca_bin_recursiva(lista, alvo, inicio, meio - 1)

vetor1 = [14,21,5,45,12,3,86,98,46,53,24,2,1,15,90,47]
vetor2 = [1,2,3,5,12,14,15,21,24,45,46,47,53,86,90,98]

teste = [14, 46, 90, 50]
for i in range(len(teste)):
    print(f"Para {teste[i]} no vetor 1:", busca_bin_recursiva(vetor1, teste[i]))
    print(f"Para {teste[i]} no vetor 2:", busca_bin_recursiva(vetor2, teste[i]))