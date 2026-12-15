
class Producto:
    """Representa un producto disponible en el restaurante."""

    def __init__(self, nombre, categoria, precio):
        # Inicializamos los atributos del producto.
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_informacion(self):
        # Muestra los datos del producto.
        print(f"Nombre: {self.nombre}")
        print(f"Categoría: {self.categoria}")
        print(f"Precio: ${self.precio:.2f}")

    def __str__(self):
        # Devuelve la información del producto como texto.
        return f"{self.nombre} | {self.categoria} | ${self.precio:.2f}"
