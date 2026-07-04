from seres_vivos.ser_vivo import SerVivo  # Corregido a ser_vivo

class Mamifero(SerVivo):
    def __init__(self, nombre, edad, especie, tipo_piel, habitad, gestacion):
        super().__init__(nombre, edad, especie)
        self.tipo_piel = tipo_piel
        self.habitad = habitad
        self.gestacion = gestacion

    # metodos publicos
    def amamantar(self):
        print(f"{self.nombre} está amamantando a sus crías.")

    # dar a luz en mamiferos segun los metodos de gestacion
    def dar_a_luce(self):
        print(f"{self.nombre} está dando a luz después de {self.gestacion} meses de gestación.")

    def mostrar_informacion(self):
        super().mostrar_informacion()  # Corregido: añadidos los paréntesis ()
        print(f"Tipo de piel: {self.tipo_piel}")
        print(f"Hábitat: {self.habitad}")
        print(f"Gestación: {self.gestacion} meses")