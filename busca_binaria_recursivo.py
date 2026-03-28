def busca_binaria_recursivo(lista, alvo, inicio=0, fim=None):
    
    if fim is None:
        fim = len(lista) - 1
    if inicio > fim:
        return -1  
    meio = (inicio + fim) // 2
    mosca = lista[meio]

    if alvo == mosca:
        return meio
    elif alvo > mosca:
        return busca_binaria_recursivo(lista, alvo, meio + 1, fim)
    else:
        return busca_binaria_recursivo(lista, alvo, inicio, meio - 1)

lista = [6, 9, 10, 15, 20, 23, 29, 36, 40, 43]
print(lista)
alvo = int(input("Digite um número para busca: "))
n = busca_binaria_recursivo(lista,alvo)

if n == -1:
    print("Número não encontrado.")
else:
    print(f"O número esta na posição {n} do vetor")
