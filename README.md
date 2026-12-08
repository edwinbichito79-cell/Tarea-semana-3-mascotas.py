# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

## Nombre del estudiante
Edwin Vinicio Andrade Oviedo

## Descripción de los programas desarrollados
Este proyecto implementa un sistema básico de gestión de mascotas en Python utilizando dos paradigmas distintos para resolver el mismo requerimiento (registrar y mostrar nombre, especie y edad):

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Resuelve el problema mediante funciones (`registrar_mascota`, `mostrar_mascota`, `main`), variables y diccionarios, solicitando los datos por teclado sin utilizar clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/mascota.py` y `programacion_poo/main.py`):** Modela la entidad `Mascota` en un módulo independiente con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`, instanciando objetos y ejecutando sus comportamientos desde `main.py`.

## Reflexión sobre las diferencias encontradas
Al comparar ambos enfoques sobre el mismo problema, la principal diferencia está en cómo se agrupan y protegen los datos frente a las operaciones que actúan sobre ellos. En la **programación tradicional**, los datos viajan en estructuras externas (como diccionarios) y las funciones operan sobre ellos desde fuera; esto resulta directo y sencillo para scripts pequeños o captura interactiva rápida, pero exige mantener convenciones de claves y pasar estructuras manualmente conforme crece el sistema.

En la **programación orientada a objetos**, la abstracción permite encapsular los datos (`nombre`, `especie`, `edad`) junto con los comportamientos propios de la entidad (`mostrar_informacion()` y `hacer_sonido()`) dentro de una clase. Separar la definición de la clase (`mascota.py`) de su ejecución (`main.py`) mejora la modularidad, facilita la reutilización de cada objeto con su propio estado interno y sienta una base más ordenada para extender el sistema con nuevas reglas o tipos de entidades sin duplicar lógica.