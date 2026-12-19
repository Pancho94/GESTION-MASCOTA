# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Antonio Francisco Pozo Zambrano   Curso: 2/ D
**Asignatura:** Programación Orientada a Objetos – Tarea Semana 3

## Descripción de los programas

Se desarrolló un pequeño sistema de gestión de mascotas con dos enfoques. En ambos se manejan los mismos datos: nombre, especie y edad.

### 1. Programación Tradicional (`programacion_tradicional/tradicional.py`)
Usa únicamente variables y funciones, sin clases ni objetos. Las funciones `registrar_mascota()` y `mostrar_informacion()` piden los datos por teclado (validando que la edad sea un número entero) y los muestran de forma organizada. Los datos viajan entre funciones como variables sueltas.

### 2. Programación Orientada a Objetos (`programacion_poo/`)
Está separado en dos archivos:
- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: crea dos objetos de la clase `Mascota` (TOBI y CLOI), ejecuta sus métodos y muestra la información de cada uno.

## Cómo ejecutar

```bash
# Programa tradicional
python programacion_tradicional/tradicional.py

# Programa orientado a objetos
cd programacion_poo
python main.py
```

## Reflexión: diferencias encontradas

En la Programación Tradicional los datos y las funciones están separados: la información de la mascota se maneja con variables sueltas que hay que pasar como parámetros a cada función. Funciona bien para un problema pequeño, pero si se quisiera manejar varias mascotas, el código se volvería más largo y difícil de mantener, porque habría que repetir variables o usar listas desordenadas.

En la Programación Orientada a Objetos, los datos (atributos) y los comportamientos (métodos) se agrupan en la clase `Mascota`. Cada objeto guarda su propia información y sabe mostrarla o hacer su sonido, lo que permite crear varias mascotas fácilmente sin repetir código. La abstracción ayuda a modelar una mascota real de forma clara, y separar el código en `mascota.py` y `main.py` lo hace más ordenado y reutilizable.

En conclusión, la programación tradicional es más directa para tareas simples, mientras que la POO ofrece mejor organización, reutilización y escalabilidad cuando el sistema crece.
