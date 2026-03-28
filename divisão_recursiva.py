def dividir(dividendo, divisor):
    if dividendo < divisor: 
        return 0
    else: 
        return 1 + dividir(dividendo-divisor,divisor)


#PROGRAMA PRINCIPAL
dividendo = int(input("Dividendo: "))
divisor = int(input("Divisor: "))
print(dividir(dividendo,divisor))