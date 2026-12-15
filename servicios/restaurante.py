
class Restaurante:
    """Administra los productos y clientes del restaurante."""

    def __init__(self, nombre):
        # Inicializamos los datos del restaurante.
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        # Registra un producto en la lista.
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        # Registra un cliente en la lista.
        self.clientes.append(cliente)

    def mostrar_productos(self):
        # Muestra todos los productos registrados.
        print("\nPRODUCTOS REGISTRADOS:")
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        # Muestra todos los clientes registrados.
        print("\nCLIENTES REGISTRADOS:")
        for cliente in self.clientes:
            print(f"- {cliente}")
