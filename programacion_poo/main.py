from mascota import Mascota

mascota1 = Mascota("Tobi", "perro", 9)
mascota2 = Mascota("Cloi", "Gato", 3)

for mascota in (mascota1, mascota2):
    mascota.mostrar_informacion()
    mascota.hacer_sonido()