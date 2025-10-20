# Determinar si es par o impar
numero = int(input("Ingresa un numero entero: "))
if numero % 2 == 0:
    print("El numero", numero, "es par.")
else:
    print("El numero", numero, "es impar.")

# bucle for
numeros = [1, 2, 3, 4, 5]
print("Cuadrado de los numeros del 1 al 5:")
for num in numeros:
    print("El cuadrado de", num, "es", num**2)

# bucle while
entrada=""
while entrada != "salir":
    entrada = input("Escribe 'salir' para terminar el programa: ")
    print("Escribiste:", entrada)
    print("Saliendo del programa, gracias")
    