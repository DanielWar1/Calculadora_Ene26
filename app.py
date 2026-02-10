def menu():
    print("*** C A L C U L A D O R A ***")
    print("*** MENU ***")
    print("1. Suma")
    print("2. Salir")
    op= input("Selecciona una opcion ->")
    return op

def suma(a,b):  
    return round (a + b, 2)

if __name__ == "__main__":

    while True:
        op = menu()

        if op in ["1","2"]:
            
            if op == "2":
                print("Gracias por usar la calculadora")
                break

            if op == "1":
                a = float(input("Digite el primer número: "))
                b = float(input("Digite el segundo número: "))
                resultado = suma(a,b)
                print("La suma de ", a, " + ", b, " es: ", resultado)

        else:
            print("Opción no válida, por favor seleccione una opción del menú")

#a = float(input("Digite o primeiro número: "))
#b = float(input("Digite o segundo número: "))

#resultado = round (a + b, 2)

#print("La suma de ", a, " + ", b, " es: ", resultado)