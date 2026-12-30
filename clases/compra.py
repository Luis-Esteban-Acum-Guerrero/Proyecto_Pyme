from producto import Producto
from usuario import Usuario
from empresa import Empresa

class Compra:
    # Agrupa los productos, importes y estado de una compra.
    def __init__(self, id: int, productos: int, monto_neto: float, cantidad: int,
                  metodo_pago: str, iva: float, total: float, subtotal: float,
                  estado_compra: str, fecha_compra: str):
        self._id=id
        self._productos=productos
        self.monto_neto=monto_neto
        self._cantidad=cantidad
        self._metodo_pago=metodo_pago
        self.iva=iva
        self.monto_total=total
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

