from producto import Producto
from usuario import Usuario
from empresa import Empresa

class Compra:
    # Agrupa los productos, importes y estado de una compra.
    def __init__(self, id_compra: int, productos: int, monto: float, cantidad: int,
                  metodo_pago: str, iva: float, monto_total: float, subtotal: float,
                  estado_compra: str, fecha_compra: str):
        self._id_compra=id_compra
        self._productos=productos
        self.monto=monto
        self._cantidad=cantidad
        self._metodo_pago=metodo_pago
        self.iva=iva
        self.monto_total=monto_total
        self.__subtotal=subtotal
        self.__estado_compra=estado_compra
        self.__fecha_compra=fecha_compra


    def procesar_pago(self):
        # Evita marcar como pagada una compra inválida o duplicar un pago simulado.
        if not isinstance(self._cantidad, int) or isinstance(self._cantidad, bool) or self._cantidad <= 0:
            raise ValueError("La cantidad de productos debe ser un entero mayor que cero.")
        if not isinstance(self.monto_total, (int, float)) or self.monto_total <= 0:
            raise ValueError("El total de la compra debe ser mayor que cero.")
        if not isinstance(self._metodo_pago, str) or not self._metodo_pago.strip():
            raise ValueError("Debe especificar un método de pago.")
        if str(self.__estado_compra).casefold() == "pagada":
            return False
        self.__estado_compra="pagada"
        print(f"Monto total: {self.monto_total}")
        print(f"Metodo de pago: {self._metodo_pago}")
        return True

    def añadir_al_carrito(self, carrito, cantidad=1):
        # Permite añadir un producto al carrito de compras, verificando que la cantidad solicitada no supere el stock disponible.
        if not isinstance(carrito, dict):
            raise TypeError("El carrito debe ser un diccionario de producto a cantidad.")
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")
        cantidad_actual = carrito.get(self._id, 0)
        if cantidad_actual + cantidad > self.stock:
            raise ValueError("La cantidad solicitada supera el stock disponible.")
        carrito[self._id] = cantidad_actual + cantidad
        return carrito

