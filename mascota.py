# Clase Mascota
# Contiene los atributos y metodos de cada mascota

class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion
    def mostrar_informacion(self):
        print("\n--- INFORMACION DE LA MASCOTA ---")
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

    # Metodo para mostrar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "gato":
            print("Sonido: Miau miau")
        elif self.especie.lower() == "perro":
            print("Sonido: Guau guau")
        else:
            print("Sonido: La mascota hace un sonido.")
