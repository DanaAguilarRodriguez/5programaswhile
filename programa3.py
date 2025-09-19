#programa3
#Dama Aguilar Rodriguez
opcion = "S"
suma = 0
contador = 0

while opcion == "S":
    calificacion = float(input("Escribe una calificación: "))
    suma += calificacion
    contador += 1
    opcion = input("¿Deseas continuar [S/N]? ")

if contador > 0:
    promedio = suma / contador
    print("El promedio es:", promedio)
else:
    print("No se ingresaron calificaciones.")