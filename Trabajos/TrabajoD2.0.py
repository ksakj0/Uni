while True:
        print("\n ~~ MENÚ ~~")
        print("1. Tabla de multiplicar")
        print("2. Factorial")
        print("3. Serie de n")
        print("4. SALIR")
        op=int(input("Selecciona una opcion (1-4): "))

        match op:

            case 1:
                num=int(input("De que número haremos la tabla de multiplicar? "))

                for f in range(0,11,1):
                    res=num*f
                print(f"{num} x {f} = {res}" )

            case 2:
                n=int(input("De que número obtendremos el factorial? "))
                factorial=1

                for c in range(n,0,-1):
                    factorial=factorial*c
                print(f"El numero {n} en factorial es: {factorial}")

            case 3:
                nu=int(input("Hasta que número obtendremos su serie? "))
                serie=[]

                for r in range(0,nu+1,1):
                    serie.append(r)
                print(f"\n La serie es: {serie}")

            case 4:
                print("\n Terminando ejecución :)")
                print("Cerrando programa ...")
                break

            case _:
                print("\n La opcion es inválida!")