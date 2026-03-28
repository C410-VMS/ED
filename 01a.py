def busca_seq(numero,vetor):

    print(f"\nExistem {len(vetor)} números no vetor.")
    cont = 0

    for i in range(len(vetor)):

        cont += 1

        if vetor[i] == numero:
            return(f"Número encontrado no índice {i} do vetor.\nNúmero de comparações: {cont}.")
    return(f"Número não encontrado.\nNúmero de comparações: {cont}.")

vetor1 = [14,21,5,45,12,3,86,98,46,53,24,2,1,15,90,47]
vetor2 = [1,2,3,5,12,14,15,21,24,45,46,47,53,86,90,98]

print(busca_seq(14, vetor1))
print(busca_seq(46, vetor1))
print(busca_seq(90, vetor1))
print(busca_seq(50, vetor1))
print(busca_seq(14, vetor2))
print(busca_seq(46, vetor2))
print(busca_seq(90, vetor2))
print(busca_seq(50, vetor2))