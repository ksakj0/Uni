#Funcion que calcula el area de un rectangulo
from re import match


def area(base, altura):
    area = base*altura
    print(area)


#----------------------Programa principal------------------------
base = float(input("Ingresa la base del rectangulo: "))
altura = float(input("Ingresa la altura del rectangulo: "))

area(base, altura)

#----------------------2/12/26------------------------

num1 = 4 #Variable global
num2 = 6 #Variable global

def mult(a, b): #a , b y producto son locales
    producto = a * b
    print(producto)

mult(num1, num2)
#En este caso 'num1' vendria tomando el valor de 'a' y 'num2' el valor de 'b'

dias = int(input("Ingresa la cantidad de dias trabajados: "))
p_dia = float(input("Ingresa el pago por dia: "))

def salario(dias, p_dia):
    salario = dias * p_dia
    print(salario)

salario(dias, p_dia)

#-----------------------------------------------------

print("Que desea convertir?")
print("1. Celsius a Fahrenheit")
print("2. Fahrenheit a Celsius")

opcion = int(input("Ingrese su opcion: "))

match opcion:

    case 1:
        celsius = float(input("Ingresa la temperatura en grados Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print("Temperatura en Fahrenheit: ", fahrenheit)
    case 2:
        fahrenheit = float(input("Ingresa la temperatura en grados Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5/9
        print("Temperatura en Celsius: ", celsius)
    case _:
        print("Opcion invalida")