# Punto de entrada del sistema de gestión de mascotas con POO
from mascota import Mascota


def main() -> None:
    """Crea objetos de tipo Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Creación de objetos (instancias) de la clase Mascota
    mascota_1 = Mascota(nombre="Rocky", especie="Perro", edad=3)
    mascota_2 = Mascota(nombre="Misu", especie="Gato", edad=2)
    mascota_3 = Mascota(nombre="Piolín", especie="Ave", edad=1)

    mascotas = [mascota_1, mascota_2, mascota_3]

    # Recorrido de cada objeto para mostrar su información y ejecutar su comportamiento
    for indice, mascota in enumerate(mascotas, start=1):
        print(f"--- Mascota #{indice} ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print()


if __name__ == "__main__":
    main()