import math as m

def area_circulo(radio):
    area = m.pi * radio ** 2
    return area

def perimero_circulo(radio):
    peri = 2 * m.pi * radio
    return peri

if __name__ == "__main__":
    radio = float(input("Ingresa el radio del circulo: "))
    area = area_circulo(radio)
    peri = perimero_circulo(radio)
    print(f"El area del circulo es: {area}")
    print(f"El perimetro del circulo es: {peri}")

#Investigar para que sirve la instruccion if __name__ == "__main__": y explicar su funcionamiento.

#8/12 Examen teorico del tema 4
#9/12 Ecamen practico Tema 5. Modularidad - Funciones creadas por el programador -

#Jueves 10/12 Segunda oportunidad tema 1
#Viernes 11/12 2 [3]
#Lunes 14/12 4
#Martes 15/12 5