#Repaso de Examen
renglon=4
columna=2
vector=[0.00]*renglon
matriz=[[0.00]*columna for _ in range(2)]
def almacenar():
    r=0
    while(r<len(vector)):
        estaturas=int(input(f"Agrega una estatura para casillero {r}: "))
        if estaturas%2==0:
            vector[r]=estaturas
        else:
            r=r-1
        r=r+1
def mostrar():
    for r in range(0,len(vector),1):
        print(vector[r], end=" ")
def borrar():
    buscar=int(input("Que estatura quieres borrar? "))
    for l in range(0,len(vector),1):
        if vector[l]==buscar:
            vector[l]=0
def modificar():
    buscar=int(input("Que estatura quieres modificar? "))
    for l in range(0,len(vector),1):
        if vector[l]==buscar:
            vector[l]=int(input("Da la nueva estatura: "))
    print("\n Muestra modificada")
    for r in range(0,len(vector),1):
        print(vector[r], end=" ")
def promediar():
    suma=0
    for x in range(0,len(vector),1):
        suma=suma+vector[x]
    promedio=suma/len(vector)
    return promedio
def pasarAmatriz():
    f=0
    for r in range(0,2,1):
        print()
        for c in range(0,2,1):
            matriz[r][c]=vector[f] ##
            print(matriz[r][c], end=" ")
            f=f+1
if __name__=="__main__":
    while True:
        print("\n ~ MENÚ ~")
        print("1. Almacenar en vector")
        print("2. Mostrar en vector")
        print("3. Borrar en vector")
        print("4. Modificar en vector")
        print("5. Promediar en vector")
        print("6. Pasar a matriz")
        print("7. SALIR")
        op=int(input("Selecciona una opcion (1-7): "))
        match op:
            case 1:
                almacenar()
            case 2:
                mostrar()
            case 3:
                borrar()
            case 4:
                modificar()
            case 5:print("El promedio es: ", promediar())
            case 6:
                pasarAmatriz()
            case 7:
                print("\n Terminando ejecución :)")
                print("Cerrando programa ...")
                break
            case _:
                print("\n La opcion es inválida!")