
class Cliente:
    """Representa a un cliente del restaurante."""

    def __init__(self, nombre, telefono):
        # Inicializamos los atributos del cliente.
        self.nombre = nombre
        self.telefono = telefono

    def mostrar_informacion(self):
        # Muestra los datos del cliente.
        print(f"Nombre: {self.nombre}")
        print(f"Teléfono: {self.telefono}")

    def __str__(self):
        # Devuelve la información del cliente como texto.
        return f"{self.nombre} | Teléfono: {self.telefono}"
