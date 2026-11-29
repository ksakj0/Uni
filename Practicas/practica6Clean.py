numero_factura = 0
fecha = "07/06/2021"
tasa_iva = 0.16


def generar_factura():
    global numero_factura, fil, clave, descripcion, cantidad, precio

    fil = int(input("Ingrese el número de productos (entre 3 y 10): "))
    while fil < 3 or fil > 10:
        print("Número de productos inválido. Por favor, ingrese un número entre 3 y 10.")
        fil = int(input("Ingrese el número de productos (entre 3 y 10): "))

    clave = [0] * fil
    descripcion = [""] * fil
    cantidad = [0] * fil
    precio = [0] * fil

    for i in range(fil):
        clave[i] = int(input(f"Ingrese la clave del producto {i + 1}: "))
        descripcion[i] = input(f"Ingrese la descripción del producto {i + 1}: ")
        cantidad[i] = int(input(f"Ingrese la cantidad del producto {i + 1}: "))
        precio[i] = float(input(f"Ingrese el precio del producto {i + 1}: "))

    numero_factura += 1


def mostrar_factura():
    print(f"\n=={'FACTURA':^54}==\n")
    print(f"Factura No. {numero_factura:<26}Fecha: {fecha}\n")
    print(f"{'Clave':<8}{'Descripción':<20}{'Cantidad':>10}{'Precio':>10}{'Importe':>10}")
    separador = "-" * 58
    print(separador)

    subtotal = 0
    for i in range(fil):
        importe = cantidad[i] * precio[i]
        subtotal += importe
        print(f"{clave[i]:<8}{descripcion[i]:<20}{cantidad[i]:>10}{precio[i]:>10.2f}{importe:>10.2f}")

    iva = subtotal * tasa_iva
    total = subtotal + iva
    print(separador)
    print(f"{'Subtotal:':>48}{subtotal:>10.2f}")
    print(f"{'IVA (16%):':>48}{iva:>10.2f}")
    print(f"{'Total:':>48}{total:>10.2f}")
    print()


def primero():
    print(f"Precio del primer producto: {precio[0]:.2f}")


def ultimo():
    print(f"Precio del último producto: {precio[-1]:.2f}")


def comparar():
    palabra1 = input("Ingrese una palabra: ").lower()
    palabra2 = input("Ingrese otra palabra: ").lower()

    if palabra1 == palabra2:
        print("Las palabras son iguales.")
    else:
        print("Las palabras son diferentes.")


def char():
    palabra = input("Ingrese una palabra: ")
    print(f"Primer carácter: {palabra[0]}")
    print(f"Último carácter: {palabra[-1]}")


def ascii():
    caracter = input("Ingrese un carácter: ")
    print(f"Código ASCII: {ord(caracter)}")


def edad():
    anios = int(input("Ingrese su edad: "))
    return anios >= 18


def byte():
    numero = float(input("Ingrese un número: "))
    if numero < 0:
        return bytes([0])
    elif numero > 0:
        return bytes([1])

def pausa():
    input("\nPresione ENTER para continuar...")


if __name__ == "__main__":
    while True:
        print(f"\n{'===':^25}MENU DE LA PRACTICA 6{'===':^25}\n")
        print(f"{'':^10}1. Generar factura")
        print(f"{'':^10}2. Mostrar factura")
        print(f"{'':^10}3. Mostrar precio del primer producto")
        print(f"{'':^10}4. Mostrar precio del último producto")
        print(f"{'':^10}5. Comparar dos palabras")
        print(f"{'':^10}6. Mostrar primer y último carácter")
        print(f"{'':^10}7. Mostrar código ASCII")
        print(f"{'':^10}8. Verificar mayoría de edad")
        print(f"{'':^10}9. Mostrar signo como byte")
        print(f"{'':^10}10. Salir")
        op = input("\nIngresa una opción (1-10): ")

        match op:
            case "1":
                print(f"\n=={'CAPTURA DE PRODUCTOS':^30}==\n")
                generar_factura()
                print("\nFactura generada correctamente.")
                pausa()

            case "2":
                if numero_factura == 0:
                    print("\nPrimero genere una factura (opción 1).")
                else:
                    mostrar_factura()
                pausa()

            case "3":
                if numero_factura == 0:
                    print("\nPrimero genere una factura (opción 1).")
                else:
                    primero()
                pausa()

            case "4":
                if numero_factura == 0:
                    print("\nPrimero genere una factura (opción 1).")
                else:
                    ultimo()
                pausa()

            case "5":
                comparar()
                pausa()

            case "6":
                char()
                pausa()

            case "7":
                ascii()
                pausa()

            case "8":
                print(edad())
                pausa()

            case "9":
                print(byte())
                pausa()

            case "10":
                print("\nSaliendo del programa...")
                break

            case _:
                print("\nOpción no válida.")
                pausa()
