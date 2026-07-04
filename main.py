from seres_vivos.ser_vivos import SerVivo
from mamiferos.mamifero import Mamifero
from personas.persona import Persona

#crear una funcion para probar las clases
def probar_clases():
    # Crear un objeto de la clase SerVivo
    ser_vivo = SerVivo("Organismo", 1, "Especie desconocida")
    ser_vivo.mostrar_informacion()
    ser_vivo.morir()

    print("\n")

    # Crear un objeto de la clase Mamifero
    ballena = Mamifero("Ballena", 5, "Balaenoptera musculus", "Piel sin pelo", 10)
    ballena.mostrar_informacion()
    ballena.amamantar()
    ballena.dar_a_luz()

    print("\n")

    # Crear un objeto de la clase Persona
    persona = Persona("Juan", 30, "Homo sapiens", "Piel con pelo", 9, "Ingeniero")


if __name__ == "__main__":
    probar_clases()
    persona.mostrar_informacion()