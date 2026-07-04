from mamiferos.mamifero import Mamifero

class Persona(Mamifero):
    def __init__(self, nombre, edad, especie="Homo sapiens", tipo_piel="Piel con pelo", habitad="Habitat desconocido", gestacion=9, profesion=""):

    super().__init__(nombre, edad, especie, tipo_piel, habitad, gestacion)
    self.profesion = profesion


    def alimentarse(self):
        return super().alimentarse()
    
        def trabajar (self):

        print(f"{self.nombre} está trabajando como {self.profesion}.")


    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Profesión: {self.profesion}")