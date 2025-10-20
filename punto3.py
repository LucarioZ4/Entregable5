# Lista de nombres de estudiantes 
estudiantes = ["Gladston", "Stephany", "Luis", "Carlos"]

print("Lista Estudiantes")
for nombre in estudiantes:
    print(nombre)

# Diccionario de Información de contacto
contacto = {
    "nombre": "Gladston Huffington",
    "Correo": "ghuffington@unicesar.edu.co"
}

print("\nInformación de contacto:")
for clave, valor in contacto.items():
    print(f"{clave}: {valor}")
    
#Agregar elementos a esta Lista
opcion = input("\n ¿Quieres agregar a la lista(L) o actualizar el diccionario(D)?")
if opcion.lower() == "l":
    nuevo_estudiante = input("Ingrese el numero del nuevo estudiante: ")
    estudiantes.append(nuevo_estudiante)
elif opcion.lower() == "d":
    nuevo_correo = input("Ingrese el nuevo correo: ")
    contacto["Correo"] = nuevo_correo
    print("Diccionario Actualizado: ", contacto)
else:
    print("Opcion no valida")
