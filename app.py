def menu():
    print("*** C A L C U L A D O R A ***")
    print("*** MENU ***")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Salir")
    op= input("Selecciona una opcion ->")
    return op

def suma(a,b):  
    return round (a + b, 2)

def resta(a,b):
    return round(a - b, 2)

def division(a,b):
    if b == 0:
        return None
    return round(a / b, 2)

def multiplicacion(a,b):
    return round(a * b, 2)

def input_number(prompt):
    while True:
        s = input(prompt).strip()
        if s == "":
            print("Entrada vacía. Intente de nuevo.")
            continue
        s = s.replace(',', '.')
        try:
            return float(s)
        except ValueError:
            print("Número inválido. Use 1.5 o 1,5 por ejemplo. Intente de nuevo.")

if __name__ == "__main__":

    while True:
        op = menu()

        if op in ["1","2","3","4","5"]:
            
            if op == "5":
                print("Gracias por usar la calculadora")
                break

            if op == "1":
                a = input_number("Digite el primer número: ")
                b = input_number("Digite el segundo número: ")
                resultado = suma(a,b)
                print("La suma de ", a, " + ", b, " es: ", resultado)

            if op == "2":
                a = input_number("Digite el primer número: ")
                b = input_number("Digite el segundo número: ")
                resultado = resta(a,b)
                print("La resta de ", a, " - ", b, " es: ", resultado)

            if op == "3":
                a = input_number("Digite el primer número: ")
                b = input_number("Digite el segundo número: ")
                resultado = multiplicacion(a,b)
                print("La multiplicación de ", a, " * ", b, " es: ", resultado)

            if op == "4":
                a = input_number("Digite el primer número: ")
                b = input_number("Digite el segundo número: ")
                resultado = division(a,b)
                if resultado is None:
                    print("Error: División por cero no permitida")
                else:
                    print("La división de ", a, " / ", b, " es: ", resultado)

        else:
            print("Opción no válida, por favor seleccione una opción del menú")