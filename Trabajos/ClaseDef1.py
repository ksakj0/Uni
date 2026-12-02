#Funcion que calcula el area de un rectangulo
def area(base, altura):
    area = base*altura
    print(area)


#----------------------Programa principal------------------------
base = float(input("Ingresa la base del rectangulo: "))
altura = float(input("Ingresa la altura del rectangulo: "))

area(base, altura)