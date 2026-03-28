def inverter_iterativo(frase):
    resultado = ""
    for i in range(len(frase) - 1, -1, -1):
        resultado += frase[i]
    return resultado



def inverter_recursivo(frase, indiceAtual=None):
    if indiceAtual is None:
        indiceAtual = len(frase) - 1
    elif indiceAtual >= len(frase):
        indiceAtual = len(frase) - 1
    if indiceAtual == 0: #condicao de parada
        return frase[0]
    elif indiceAtual >= 1:
        return frase[indiceAtual] + inverter_recursivo(frase, indiceAtual-1)
    else:
        return ""

    


#PROGRAMA PRINCIPAL
frase = input("Digite uma frase: ")
print(inverter_recursivo(frase))