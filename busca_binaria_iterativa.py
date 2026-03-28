def busca_binaria_iterativa(lista, alvo):
    inicio = 0
    fim = len(lista) -1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        mosca = lista[meio]

        if alvo == mosca:
            return meio
        elif alvo > mosca:
            inicio = meio + 1
        elif alvo < mosca:
            fim = meio -1
    return -1

lista = [6, 9, 10, 15, 20, 23, 29, 36, 40, 43]
print(lista)
alvo = int(input("Digite um número para busca: "))
n = busca_binaria_iterativa(lista,alvo)

if n == -1:
    print("Número não encontrado.")
else:
    print(f"O número esta na posição {n} do vetor")