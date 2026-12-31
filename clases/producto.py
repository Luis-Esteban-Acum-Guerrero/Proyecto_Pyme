from empresa import Empresa

class Producto:
    def __init__(self, id_producto: int, nombre: str, categoria: str, precio: float, tipo_producto: str, reportes: int, valoraciones: int, descripcion: str, stock: int, estado_activo: bool):
        self._id_producto = id_producto
        self.nombre = nombre
        self.__categoria = categoria
        self.precio = precio
        self.__tipo_producto = tipo_producto
        self.__reportes = reportes
        self.valoraciones = valoraciones
        self.descripcion = descripcion
        self.stock = stock
        self.__estado_activo = estado_activo

    def procesar_pago(self, cantidad):
        # Procesa el pago de un producto, verificando que la cantidad solicitada no supere el stock disponible.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        if cantidad > self.stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        self.stock-=cantidad
        return self.precio * cantidad

    def actualizar_descripcion(self, nueva_descripcion):
        # Permite actualizar la descripción del producto.
        if not isinstance(nueva_descripcion, str) or not nueva_descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")
        self.descripcion = nueva_descripcion
        return self.descripcion