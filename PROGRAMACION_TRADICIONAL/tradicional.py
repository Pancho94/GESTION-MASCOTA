
def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    # Se repite la pregunta hasta que la edad sea un número entero válido
    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ").strip()
        if edad_texto.isdigit():
            edad = int(edad_texto)
            break
        print("Edad no válida. Ingrese un número entero positivo.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada la información registrada."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("=====================================")


def main():
    """Función principal: orquesta el registro y la visualización."""
    print("--- Sistema de gestión de mascotas (Programación Tradicional) ---")
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


# Punto de entrada del programa
if __name__ == "__main__":
    main()