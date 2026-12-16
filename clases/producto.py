from empresa import Empresa

class Producto:
    def __init__(self, id, nombre, categoria, precio, tipo_producto, reportes, valoraciones, descripcion, stock, estado_activo):
        self.__id = id
        self.nombre = nombre
        self._categoria = categoria
        self.precio = precio
        self._tipo_producto = tipo_producto
        self._reportes = reportes
        self.valoraciones = valoraciones
        self.descripcion = descripcion
        self.__stock = stock
        self._estado_activo = estado_activo

    def añadir_al_carrito(self, carrito, cantidad=1):
        if not isinstance(carrito, dict):
            raise TypeError("El carrito debe ser un diccionario de producto a cantidad.")
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        cantidad_actual = carrito.get(self.id, 0)
        if cantidad_actual + cantidad > self.stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        carrito[self.id] = cantidad_actual + cantidad
        return carrito

    def procesar_pago(self, cantidad):
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        if cantidad > self.stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        self.stock-=cantidad
        return self.precio * cantidad

    def actualizar_descripcion(self, nueva_descripcion):
        if not isinstance(nueva_descripcion, str) or not nueva_descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")
        self.descripcion = nueva_descripcion
        return self.descripcion