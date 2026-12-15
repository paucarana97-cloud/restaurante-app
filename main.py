
# Importamos las clases de los diferentes módulos.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Creamos un objeto de tipo Restaurante.
restaurante = Restaurante("Sabor Casero")

# Creamos objetos de tipo Producto.
producto1 = Producto("Seco de pollo", "Plato principal", 3.50)
producto2 = Producto("Encebollado", "Plato principal", 4.00)
producto3 = Producto("Jugo de naranja", "Bebida", 1.50)

# Creamos objetos de tipo Cliente.
cliente1 = Cliente("Ana Paucar", "0991234567")
cliente2 = Cliente("Maria Lopez", "0987654321")

# Registramos los productos en el restaurante.
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Registramos los clientes en el restaurante.
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostramos la información del restaurante.
print("================================")
print("     SISTEMA DE RESTAURANTE")
print("================================")
print(f"\nRESTAURANTE: {restaurante.nombre}")

# Mostramos los registros.
restaurante.mostrar_productos()
restaurante.mostrar_clientes()

print("\n================================")
print("Sistema ejecutado correctamente.")
