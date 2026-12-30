from empresa import Empresa

class Producto:
    def __init__(self, id, nombre, categoria, precio, tipo_producto, reportes, valoraciones, descripcion, stock, estado_activo):
        self._id = id
        self.nombre = nombre
        self.__categoria = categoria
        self.precio = precio
        self.__tipo_producto = tipo_producto
        self.__reportes = reportes
        self.valoraciones = valoraciones
        self.descripcion = descripcion
        self.__stock = stock
        self.__estado_activo = estado_activo

    def añadir_al_carrito(self, carrito, cantidad=1):
        # Permite añadir un producto al carrito de compras, verificando que la cantidad solicitada no supere el stock disponible.
        if not isinstance(carrito, dict):
            raise TypeError("El carrito debe ser un diccionario de producto a cantidad.")
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        cantidad_actual = carrito.get(self._id, 0)
        if cantidad_actual + cantidad > self.__stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        carrito[self._id] = cantidad_actual + cantidad
        return carrito

    def procesar_pago(self, cantidad):
        # Procesa el pago de un producto, verificando que la cantidad solicitada no supere el stock disponible.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        if cantidad > self.__stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        self.__stock-=cantidad
        return self.precio * cantidad

    def actualizar_descripcion(self, nueva_descripcion):
        # Permite actualizar la descripción del producto.
        if not isinstance(nueva_descripcion, str) or not nueva_descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")
        self.descripcion = nueva_descripcion
        return self.descripcion