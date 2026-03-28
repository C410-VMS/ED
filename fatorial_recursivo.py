def fatorial_recursivo(numero):
    if numero == 0 or numero == 1:
        return 1
    else:
        return numero * fatorial_recursivo(numero - 1)
    
num = int(input("Digite um número para calcular seu fatorial: "))
print(f"{num}! = {fatorial_recursivo(num)}")