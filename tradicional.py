# Sistema de gestion de mascotas
# Programacion Tradicional

# Funcion para registrar los datos de la mascota
def registrar_mascota():
    print("REGISTRO DE MASCOTA")

    nombre = input("Ingrese el nombre: ")
    especie = input("Ingrese la especie: ")
    edad = input("Ingrese la edad: ")

    return nombre, especie, edad


# Funcion para mostrar la informacion registrada
def mostrar_informacion(nombre, especie, edad):
    print("\n--- INFORMACION DE LA MASCOTA ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)


# Funcion principal del programa
def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


# Ejecutar el programa
if __name__ == "__main__":
    main()
