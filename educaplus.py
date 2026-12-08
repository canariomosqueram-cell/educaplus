# EducaPlus - Michael Canario Mosquera
# Programa para calcular mi promedio

print("Bienvenido a EducaPlus")

cantidad = int(input("Ingrese cuantas materias tiene: "))
suma = 0

# Uso for porque ya se cuantas veces se repite
for i in range(cantidad):
    nota = int(input("Ingrese la nota: "))
    suma = suma + nota

promedio = suma / cantidad

print("La suma de sus notas es: ", suma)
print("Su promedio es: ", promedio)

# Uso if para saber si aprobo
if promedio >= 7:
    print("Usted aprobo, felicidades")
else:
    if promedio >= 5:
        print("Usted paso raspando, debe repasar mas")
    else:
        print("Usted no aprobo, a repasar")

# Mini repaso con while
print("Vamos a repasar")
respuesta = ""
while respuesta != "4":
    respuesta = input("Cuanto es 2 + 2? ")
    if respuesta != "4":
        print("Intente de nuevo")

print("Muy bien, esa es la respuesta correcta")

print("Gracias por usar EducaPlus")
