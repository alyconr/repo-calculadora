def  mostar_menu():

    print("\n--- Selecciona una operación ---")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")

def realizar_operacion(opcion, num1, num2):
    if opcion == 1:
        return num1 + num2
    elif opcion == 2:
        return num1 - num2
    elif opcion == 3:
        return num1 * num2
    elif opcion == 4:
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: División por cero"
    else:
        return "Opción no válida"
