
# Sistema de Gestión de Restaurante

## Datos del estudiante

**Nombre:** Ana Gabriela Paucar

**Asignatura:** Programación Orientada a Objetos

**Semana:** 4

## Descripción del proyecto

El proyecto consiste en desarrollar un sistema básico de gestión de restaurante utilizando Python y Programación Orientada a Objetos (POO).

El sistema permite registrar productos y clientes, almacenar su información y mostrar los registros en la consola.

## Estructura del proyecto

- **modelos/producto.py:** contiene la clase Producto, que representa los platos y bebidas del restaurante.
- **modelos/cliente.py:** contiene la clase Cliente, que almacena los datos de los clientes.
- **servicios/restaurante.py:** contiene la clase Restaurante, encargada de administrar los productos y clientes.
- **main.py:** es el archivo principal, donde se importan las clases, se crean los objetos y se ejecuta el sistema.

## Conceptos aplicados

- Clases y objetos.
- Constructores `__init__()`.
- Atributos y métodos.
- Método especial `__str__()`.
- Listas para almacenar objetos.
- Importaciones entre módulos.
- Organización modular del proyecto.

## Reflexión

La organización modular permite dividir un programa en archivos con responsabilidades específicas. Esto facilita la comprensión, el mantenimiento y la reutilización del código. Además, separar los modelos, los servicios y el archivo principal ayuda a desarrollar programas más ordenados y fáciles de modificar.

## Ejecución

Para ejecutar el programa, abrir la terminal en la carpeta restaurante_app y escribir:

```bash
python main.py
```
