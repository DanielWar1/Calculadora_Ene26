def menu():
    print("*** C A L C U L A D O R A ***")
    print("*** MENU ***")
    print("1. Suma")
    print("2. Resta")
    print("3. Salir")
    op= input("Selecciona una opcion ->")
    return op

def suma(a,b):  
    return round (a + b, 2)

def resta(a,b):
    return round(a - b, 2)

if __name__ == "__main__":

    while True:
        op = menu()

        if op in ["1","2","3"]:
            
            if op == "3":
                print("Gracias por usar la calculadora")
                break

            if op == "1":
                a = float(input("Digite el primer número: "))
                b = float(input("Digite el segundo número: "))
                resultado = suma(a,b)
                print("La suma de ", a, " + ", b, " es: ", resultado)

            if op == "2":
                a = float(input("Digite el primer número: "))
                b = float(input("Digite el segundo número: "))
                resultado = resta(a,b)
                print("La resta de ", a, " - ", b, " es: ", resultado)

        else:
            print("Opción no válida, por favor seleccione una opción del menú")