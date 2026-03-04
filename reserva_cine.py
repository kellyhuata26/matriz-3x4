# Crear matriz 3x4
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

# Pedir fila y columna 
f = int(input("ingrese fila (0 a 2): "))
c = int(input("ingrese columna (0 a 3): "))

# Reservar asiento
asientos[f][c] = 1 

# Mostrar estao de la sala 
print("estado de la sala:")

for i in range(3):
    for j in range (4):
        print(asientos[i][j], end= " ")
print ()







