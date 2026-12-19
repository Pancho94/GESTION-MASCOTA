class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"\nNombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")

    def hacer_sonido(self):
        sonidos = {"perro": "Guau guau", "gato": "Miau"}
        sonido = sonidos.get(self.especie.lower(), "(sin sonido)")
        print(f"{self.nombre} dice: {sonido}")