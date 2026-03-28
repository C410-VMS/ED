def busca_sequencial(lista, alvo):
    # Percorre cada elemento da lista e seu respectivo índice
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i  # Retorna o índice onde o alvo foi encontrado
            
    return -1  # Retorna -1 se o alvo não estiver na lista

lista = [6, 9, 10, 15, 20, 23, 29, 36, 40, 43]
print(lista)
alvo = int(input("Digite um número para busca: "))
n = busca_sequencial(lista,alvo)

if n == -1:
    print("Número não encontrado.")
else:
    print(f"O número esta na posição {n} do vetor")