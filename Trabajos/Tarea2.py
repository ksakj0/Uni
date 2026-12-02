#Tarea
def pausa():
    input(f"Presiona cualquier tecla para continuar...")

while True:
    print("Opciones:")
    print("1. Consultar productos con stock menor a una cantidad")
    print("2. Consultar calificaciones de alumnos")
    print("3. Reservar asiento en sala de cine")
    print("4. Generar matriz y mostrarla transpuesta")
    print("5. Consultar distancias entre ciudades")
    print("6. Salir")

    op = int(input("Ingresa una de opciones: "))
    match op:
        case 1:
            size = int(input("Ingrese la cantidad de productos: "))

            prod = [""]*size
            stock = [0]*size

            for i in range(size):
                prod[i] = input("Ingrese el nombre del producto: ")
                stock[i] = int(input("Ingrese la cantidad en stock: "))

            cant = int(input("Ingresa la cantidad que desea consultar: "))

            for i in range(size):
                if stock[i] < cant:
                    print(f"El producto {prod[i]} tiene menos de {cant} unidades en stock.")
                    print(f"Cantidad en stock: {stock[i]}")

            suma = 0
            for i in range(size):
                suma += stock[i]
            print(f"La cantidad total de productos en stock es: {suma}")

            mayor=0
            for i in range(size):
                if stock[i] > mayor:
                    mayor = stock[i]
                    producto_mayor = prod[i]
            print(f"El producto con mayor cantidad en stock es: {producto_mayor} con {mayor} unidades.")
            
            pausa()

        case 2:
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
                notas[i] = int(input(f"Ingrese la calificación del estudiante {i + 1}: "))

                if notas[i] < 70:
                    a[i] = notas[i]
                elif notas[i] < 80:
                    b[i] = notas[i]
                elif notas[i] < 90:
                    c[i] = notas[i]
                else:
                    d[i] = notas[i]

            print("Notas menores a 70:")
            ciclo(a)
            print("Notas de 70 a 79:")
            ciclo(b)
            print("Notas de 80 a 89:")
            ciclo(c)
            print("Notas de 90 a 100:")
            ciclo(d)

            suma1 = otro_ciclo(a)
            print(f"Cantidad de reprobados: {suma1}")

            suma2 = otro_ciclo(b)
            suma2 += otro_ciclo(c)
            suma2 += otro_ciclo(d)
            print(f"Cantidad de aprobados: {suma2}")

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

            print("   ", end="")
            for i in range(col):
                print(f"C{i + 1:<3}", end="")
            print()

            for f in range(fil):
                matriz[f] = [0]*col
                print(f"F{f + 1:<2}", end="")
                for c in range(col):
                    matriz[f][c] = int(input(f"Ingrese el valor para la posición ({f + 1}, {c + 1}): "))
                    print(f"{matriz[f][c]:<4}", end="")
                print()

            print("\n\n==MATRIZ TRANSFORMADA==\n\n")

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
            print("Saliendo del programa...")
            break

        case _:
            print("Opcion no valida...")