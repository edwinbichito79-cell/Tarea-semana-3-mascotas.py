def registrar_mascota() -> dict:
    """Solicita los datos de una mascota por teclado y devuelve un diccionario."""
    print("\n--- Registro de Mascota (Programación Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota (ej. Perro, Gato, Ave): ").strip()

    # Validación básica para asegurar que la edad sea un número entero no negativo
    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(edad_texto)
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")

    # Se almacena la información en una estructura de datos simple (diccionario)
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }
    return mascota


def mostrar_mascota(mascota: dict) -> None:
    """Muestra en consola la información de una mascota de forma organizada."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre  : {mascota['nombre']}")
    print(f"Especie : {mascota['especie']}")
    print(f"Edad    : {mascota['edad']} {'año' if mascota['edad'] == 1 else 'años'}")
    print("-" * 35)


def main() -> None:
    """Función principal que coordina el flujo del programa."""
    mascotas_registradas = []

    while True:
        nueva_mascota = registrar_mascota()
        mascotas_registradas.append(nueva_mascota)
        mostrar_mascota(nueva_mascota)

        continuar = input("¿Desea registrar otra mascota? (s/n): ").strip().lower()
        if continuar != "s":
            break

    print(f"\nTotal de mascotas registradas en la sesión: {len(mascotas_registradas)}")


if __name__ == "__main__":
    main()