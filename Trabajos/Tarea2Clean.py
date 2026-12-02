#Tarea
def pausa():
    input("\n\nPresiona ENTER para continuar...")

while True:
    print(f"\n{'===':^23}MENU PRINCIPAL{'===':^23}\n")
    print(f"{'':^10}1. Consultar productos con stock menor a una cantidad")
    print(f"{'':^10}2. Consultar calificaciones de alumnos")
    print(f"{'':^10}3. Reservar asiento en sala de cine")
    print(f"{'':^10}4. Generar matriz y mostrarla transpuesta")
    print(f"{'':^10}5. Consultar distancias entre ciudades")
    print(f"{'':^10}6. Salir")

    op = int(input("\n\nIngresa una de las 6 opciones: "))
    match op:
        case 1:
            print(f"\n\n=={'CONSULTA DE STOCK':^30}==\n")
            size = int(input("Ingrese la cantidad de productos: "))

            prod = [""]*size
            stock = [0]*size

            for i in range(size):
                prod[i] = input("\nIngrese el nombre del producto: ")
                stock[i] = int(input("Ingrese la cantidad en stock: "))

            cant = int(input("\n\nIngresa la cantidad que desea consultar: "))

            print(f"\n=={'STOCK MENOR A ' + str(cant):^30}==\n")
            for i in range(size):
                if stock[i] < cant:
                    print(f"El producto {prod[i]} tiene menos de {cant} unidades en stock.\nCantidad en stock: {stock[i]}\n")

            suma = 0
            for i in range(size):
                suma += stock[i]

            mayor = 0
            for i in range(size):
                if stock[i] > mayor:
                    mayor = stock[i]
                    producto_mayor = prod[i]

            print(f"=={'RESUMEN':^30}==\n")
            print(f"La cantidad total de productos en stock es: {suma}\nEl producto con mayor cantidad en stock es: {producto_mayor} con {mayor} unidades.")

            pausa()

        case 2:
            print(f"\n\n=={'CALIFICACIONES':^30}==\n")
            cant = int(input("Ingrese la cantidad de estudiantes: "))

            def ciclo(variable):
                for i in range(cant):
                    if variable[i] is not None:
                        print(f"{'*':<5}{variable[i]}")

            def otro_ciclo(variable1):
                suma = 0
                for i in range(cant):
                    if variable1[i] is not None:
                        suma += 1
                return suma

            notas = [0]*cant
            a = [None]*cant
            b = [None]*cant
            c = [None]*cant
            d = [None]*cant
            for i in range(cant):
                notas[i] = int(input(f"\nIngrese la calificación del estudiante {i + 1}: "))

                if notas[i] < 70:
                    a[i] = notas[i]
                elif notas[i] < 80:
                    b[i] = notas[i]
                elif notas[i] < 90:
                    c[i] = notas[i]
                else:
                    d[i] = notas[i]

            print(f"\n\n=={'NOTAS MENORES A 70':^30}==")
            ciclo(a)
            print(f"\n=={'NOTAS DE 70 A 79':^30}==")
            ciclo(b)
            print(f"\n=={'NOTAS DE 80 A 89':^30}==")
            ciclo(c)
            print(f"\n=={'NOTAS DE 90 A 100':^30}==")
            ciclo(d)

            suma1 = otro_ciclo(a)

            suma2 = otro_ciclo(b)
            suma2 += otro_ciclo(c)
            suma2 += otro_ciclo(d)
            print(f"\n=={'RESUMEN':^30}==\n")
            print(f"Cantidad de reprobados: {suma1}\nCantidad de aprobados: {suma2}")

            pausa()

        case 3:
            fil = 5
            col = 8
            abc = 'abcde'
            ocupados = 0

            cine = [None] * fil
            for f in range(fil):
                cine[f] = [None] * col
                for c in range(col):
                    cine[f][c] = 'x'

            def sala(matriz, filas, columnas):
                print(f"\n{'===':^23}SALA DE CINE{'===':^23}\n")
                print("  ", end="")
                for r in range(columnas):
                    print(f"{r + 1:<3}", end="")
                print()
                for f in range(filas):
                    print(f"{abc[f].upper():<2}", end="")
                    for i in range(columnas):
                        print(f"{matriz[f][i]:<3}", end="")
                    print()

            sala(cine, fil, col)
            input("\n\nPresiona ENTER si estas listo para elegir asiento...")
            a = input("\n\nQue fila quieres? ").lower()
            b = int(input("Que columna quieres? "))

            fila_sel = -1
            for i, j in enumerate(abc):
                if j == a:
                    fila_sel = i

            if fila_sel == -1 or b < 1 or b > col:
                print("\nFila o columna fuera de rango")
            elif cine[fila_sel][b - 1] == '☻':
                print("\nEse asiento ya esta ocupado")
            else:
                cine[fila_sel][b - 1] = '☻'
                ocupados += 1
                print("\nAsiento reservado")

            sala(cine, fil, col)

            total = fil * col
            print(f"\n\n=={'ASIENTOS LIBRES':^30}==\n\n{total - ocupados:^34}\n")
            print(f"=={'ASIENTOS OCUPADOS':^30}==\n\n{ocupados:^34}\n")

            pausa()

        case 4:
            fil = 3
            col = 4
            matriz = [None] * fil

            for f in range(fil):
                matriz[f] = [0]*col
                for c in range(col):
                    matriz[f][c] = int(input(f"Ingrese el valor para la posición ({f + 1}, {c + 1}): "))

            print(f"\n\n=={'MATRIZ ORIGINAL':^30}==\n")
            print("   ", end="")
            for i in range(col):
                print(f"C{i + 1:<3}", end="")
            print()

            for f in range(fil):
                print(f"F{f + 1:<2}", end="")
                for c in range(col):
                    print(f"{matriz[f][c]:<4}", end="")
                print()

            print(f"\n\n=={'MATRIZ TRANSPUESTA':^30}==\n")

            print("   ", end="")
            for i in range(fil):
                print(f"F{i + 1:<3}", end="")
            print()
            for c in range(col):
                print(f"C{c + 1:<2}", end="")
                for f in range(fil):
                    print(f"{matriz[f][c]:<4}", end="")
                print()

            pausa()

        case 5:
            n = 4
            ciudades = ["COL", "MAN", "TEC", "ZAP"]

            dist = [None] * n
            for i in range(n):
                dist[i] = [0] * n

            print(f"\n{'===':^23}CAPTURA DE DISTANCIAS (km){'===':^23}\n")
            for i in range(n):
                for j in range(i + 1, n):
                    while True:
                        d = float(input(f"Distancia entre {ciudades[i]} y {ciudades[j]}: "))
                        if d > 0:
                            break
                        print("La distancia debe ser mayor a 0")
                    dist[i][j] = d
                    dist[j][i] = d

            print(f"\n{'===':^23}DISTANCIAS (km){'===':^23}\n")
            print(f"{'':<6}", end="")
            for j in range(n):
                print(f"{ciudades[j]:>8}", end="")
            print()
            for i in range(n):
                print(f"{ciudades[i]:<6}", end="")
                for j in range(n):
                    print(f"{dist[i][j]:>8.1f}", end="")
                print()

            menor = dist[0][1]
            mayor = dist[0][1]
            im = 0
            jm = 1
            iM = 0
            jM = 1
            for i in range(n):
                for j in range(i + 1, n):
                    if dist[i][j] < menor:
                        menor = dist[i][j]
                        im = i
                        jm = j
                    if dist[i][j] > mayor:
                        mayor = dist[i][j]
                        iM = i
                        jM = j

            print(f"\n\n=={'PAREJA MAS CERCANA':^30}==\n")
            print(f"{ciudades[im]} - {ciudades[jm]}: {menor:.1f} km")
            print(f"\n=={'PAREJA MAS LEJANA':^30}==\n")
            print(f"{ciudades[iM]} - {ciudades[jM]}: {mayor:.1f} km")

            pausa()

        case 6:
            print("\nSaliendo del programa...")
            break

        case _:
            print("\nOpcion no valida...")