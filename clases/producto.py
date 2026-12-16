from empresa import Empresa

class Producto:
    # Describe un producto y las operaciones básicas sobre su stock.
    def __init__(self, id, nombre, categoria, precio, tipo_producto, reportes, valoraciones, descripcion, stock, estado_activo):
        self.id = id
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.tipo_producto = tipo_producto
        self.reportes = reportes
        self.valoraciones = valoraciones
        self.descripcion = descripcion
        self.stock = stock
        self.estado_activo = estado_activo

    def añadir_al_carrito(self, carrito, cantidad=1):
        # El carrito almacena cantidades por identificador y respeta el stock disponible.
        if not isinstance(carrito, dict):
            raise TypeError("El carrito debe ser un diccionario de producto a cantidad.")
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        cantidad_actual = carrito.get(self.id, 0)
        if cantidad_actual + cantidad > self.stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        carrito[self.id] = cantidad_actual + cantidad
        return carrito

    def procesar_pago(self, cantidad=1):
        # Descuenta stock y devuelve el importe; no procesa un cobro real.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        if cantidad > self.stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        self.stock-=cantidad
        return self.precio * cantidad

    def actualizar_descripcion(self, descripcion):
        if not isinstance(descripcion, str) or not descripcion.strip():
            raise ValueError("La descripción no puede estar vacía.")
        self.descripcion=descripcion.strip()
        return self.descripcion