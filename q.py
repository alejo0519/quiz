def esprimo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True


def generador_primos():
    num=2
    while True:
        if esprimo(num):
            yield num
        num += 1

def main():
    primos=generador_primos()
    while True:
        entrada = input("Ingrese 's' para ver el siguiente número primo o 'n' para salir: ")
        if entrada.lower() == 's':
            print(next(primos))
        elif entrada.lower() == 'n':
            print("Saliendo del programa.")
            break


if __name__ == "__main__":
    main()