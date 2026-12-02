vector = [0.00]*4
matriz = [[0.00]*4 for _ in range(4)]

def almacenar():
    r = 0
    while(r<len(vector)):
        peso = int((input(f"Ingrese el peso en kg del producto {r+1}: ")))
        if peso % 2 == 0:
            vector[r] = peso
        else:
            r -= 1
        r += 1

def mostrar():
    print("\nMOSTRAR DATOS DEL VECTOR")
    for r in range(0, len(vector), 1):
        print(vector[r], end=" ")

def borrar():
    mostrar()
    buscar = int(input("\nIngresar peso a borrar: "))
    for r in range(0, len(vector), 1):
        if (vector[r] == buscar):
            vector[r] = 0

def modificar():
    mostrar()
    buscar = int(input("\nIngresar peso a modificar: "))
    for r in range(0, len(vector), 1):
        if vector[r] == buscar:
            if (vector[r] == buscar):
                vector[r] = int(input("Ingrese el nuevo peso: "))
                print("Se modifico el casillero {r} ")

def pasarAmatriz():
    f = 0
    for r in range(0, 2, 1):
        for c in range(0, 2, 1):
            matriz[r][c] = vector[f]
            print("%d%d=%d" % (r,c,matriz[r][c]))
            f += 1

if __name__ == "__main__":
    op = 0
    while True:
        print("\nMENU DE OPCIONES")
        print("1. Almacenar datos en el vector")
        print("2. Mostrar datos del vector")
        print("3. Borrar un dato del vector")
        print("4. Modificar un dato del vector")
        print("5. Pasar datos del vector a la matriz")
        print("6. Salir")

        op = int(input("Ingrese una opción: "))

        match op:
            case 1:
                almacenar()
            case 2:
                mostrar()
            case 3:
                borrar()
            case 4:
                modificar()
            case 5:
                pasarAmatriz()
            case 6:
                print("Saliendo del programa...")
                break 
            case _:
                print("Opción inválida. Por favor, ingrese una opción válida.")