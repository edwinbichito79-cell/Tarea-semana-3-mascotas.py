class Mascota:
    """Representa una mascota con atributos básicos y comportamientos asociados."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        """Inicializa los atributos principales de una instancia de Mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra de forma organizada los datos registrados de la mascota."""
        unidad_edad = "año" if self.edad == 1 else "años"
        print(f"Mascota : {self.nombre}")
        print(f"Especie : {self.especie}")
        print(f"Edad    : {self.edad} {unidad_edad}")

    def hacer_sonido(self) -> str:
        """Abstrae el sonido característico según la especie de la mascota."""
        especie_normalizada = self.especie.strip().lower()

        sonidos_por_especie = {
            "perro": "¡Guau, guau!",
            "canino": "¡Guau, guau!",
            "gato": "¡Miau!",
            "felino": "¡Miau!",
            "ave": "¡Pío, pío!",
            "pájaro": "¡Pío, pío!",
            "pajaro": "¡Pío, pío!",
            "vaca": "¡Muu!",
            "cerdo": "¡Oink, oink!",
            "oveja": "¡Bee!",
        }

        sonido = sonidos_por_especie.get(especie_normalizada, "¡Sonido característico!")
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
        return sonido