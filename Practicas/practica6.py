import random as r

fil = int(input("Ingrese el número de productos (entre 3 y 10): "))
while fil < 3 or fil > 10:
    print("Número de productos inválido. Por favor, ingrese un número entre 3 y 10.")
    fil = int(input("Ingrese el número de productos (entre 3 y 10): "))

fac = [0] * fil
clave = [0] * fil
desc = [""] * fil
cant = [0] * fil
price = [0] * fil
imp = [0] * fil
suma = 0
IVA = 0.16
total = 0
date = "07/06/2021"

def generar_factura():  
    for i in range(fil):
        fac[i] += i+1
        clave[i] = int(input(f"Ingrese la clave del producto {i+1}: "))
        desc[i] = input(f"Ingrese la descripción del producto {i+1}: ")
        cant[i] = int(input(f"Ingrese la cantidad del producto {i+1}: "))
        price[i] = float(input(f"Ingrese el precio del producto {i+1}: "))

def mostrar_factura():
    suma = 0
    print(f"Factura No. {fac[0]:<28}", end="")
    print(f"Fecha: {date}\n")
    print(f"{'Clave':<10}{'Descripción':<20}{'Cantidad':<10}{'Precio':<10}{'Importe':<10}")
    for i in range(fil):
        imp[i] = cant[i] * price[i]
        suma += imp[i]
        print(f"{clave[i]:<10}{desc[i]:<20}{cant[i]:<10}{price[i]:<10}{imp[i]:<10}")
    IVA = suma * 0.16
    total = suma + IVA
    print("\n")
    print(f"{'':<30}{'Subtotal:':>15}{suma:>10.2f}")
    print(f"{'':<30}{'IVA (16%):':>15}{IVA:>10.2f}")
    print(f"{'':<30}{'Total:':>15}{total:>10.2f}")

def primero():
    print(f"Precio del primer producto: {price[0]:.2f}")

def ultimo():
    print(f"Precio del último producto: {price[-1]:.2f}")


def comparar():
    palabra = input("Ingrese una palabra: ").lower()
    palabra2 = input("Ingrese otra palabra: ").lower()
    if palabra == palabra2:
        print("Las palabras son iguales.")
    else:
        print("Las palabras son diferentes.")

def char():
    char = input("Ingrese una palabra: ")
    print(f"Primer carácter: {char[0]}")
    print(f"Último carácter: {char[-1]}")

def ascii():
    ascii = input("Ingrese un carácter: ")
    print(f"Código ASCII: {ord(ascii)}")

def edad():
    edad = int(input("Ingrese su edad: "))
    return edad>=18

def byte():
    n = float(input("Ingrese un numero: "))
    if n < 0:
        return bytes([0]) 
    elif n > 0:
        return bytes([1])

generar_factura()
mostrar_factura()
primero()
ultimo()
comparar()
char()
ascii()
print(edad())
print(byte())