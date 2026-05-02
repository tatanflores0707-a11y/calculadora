def sumar(x, y):
    return x + y


def dividir(x, y):
    if y == 0:
        return "Error: División por cero"
    return x / y

def calculadora():
    print("--- Calculadora Sencilla ---")
    print("Selecciona una operación:")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    while True:
        eleccion = input("\nIngresa tu elección (1/2/3/4) o 'q' para salir: ")

        if eleccion.lower() == 'q':
            print("Saliendo de la calculadora. ¡Hasta luego!")
            break

        if eleccion in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
            except ValueError:
                print("Entrada inválida. Por favor ingresa un número.")
                continue

            if eleccion == '1':
                print(f"Resultado: {num1} + {num2} = {sumar(num1, num2)}")

            elif eleccion == '2':
                print(f"Resultado: {num1} - {num2} = {restar(num1, num2)}")

            elif eleccion == '3':
                print(f"Resultado: {num1} * {num2} = {multiplicar(num1, num2)}")

            elif eleccion == '4':
                print(f"Resultado: {num1} / {num2} = {dividir(num1, num2)}")
        else:
            print("Entrada inválida. Por favor, selecciona una opción válida.")

if __name__ == "__main__":
    calculadora()