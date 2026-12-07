name = 'LMMJVSD'
d = []


for i in name:
    print(f"{i:<5}", end="")
print()

columna_inicial = 1  # Lunes = 0, martes = 1, ..., domingo = 6

print("     ", end="")
for dia in range(1, 32):
    fin_de_semana = (columna_inicial + dia) % 7 == 0
    print(f"{dia:<5}", end="\n" 
        if fin_de_semana or dia == 31 else "")