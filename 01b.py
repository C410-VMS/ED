vetor1 = [14,21,5,45,12,3,86,98,46,53,24,2,1,15,90,47]
vetor2 = [1,2,3,5,12,14,15,21,24,45,46,47,53,86,90,98]

print(vetor1)
print(vetor2)

def busca_bin(num, lista):
    inicio = 0
    fim = len(lista) -1
    contador = 0
    while inicio <= fim:
        meio = (inicio + fim) // 2
        meiovalor = lista[meio]

        if num == meiovalor:
            return (f"O tamanho do vetor é: {len(lista)}\n"
            f"A posição do valor no vetor é: {meio}.\n"
            f"A quantidade de passos realizadas foram: {contador}")
        elif num > meiovalor:
            inicio = meio + 1
        elif num < meiovalor:
            fim = meio -1
        contador += 1
    return (f"O tamanho do vetor é: {len(lista)}\n"
            f"A posição do valor no vetor é: Não localizado.\n"
            f"A quantidade de passos realizadas foram: {contador}")

print(busca_bin(14, vetor1))
print(busca_bin(14, vetor2))

print(busca_bin(46, vetor1))
print(busca_bin(46, vetor2))

print(busca_bin(90, vetor1))
print(busca_bin(90, vetor2))

print(busca_bin(50, vetor1))
print(busca_bin(50, vetor2))