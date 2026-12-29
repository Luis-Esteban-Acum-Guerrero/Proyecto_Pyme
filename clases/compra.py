from datetime import datetime

class Compra:
    def __init__(self, id, productos, monto_neto, cantidad,
                  metodo_pago, iva, total, subtotal,
                  estado_compra,fecha_compra):
        self.__id=id
        self._productos=productos
        self._monto_neto=monto_neto
        self._cantidad=cantidad
        self.metodo_pago=metodo_pago
        self._iva=iva
        self._total=total
        self._subtotal=subtotal
        self._estado_compra=estado_compra
        self._fecha_compra=fecha_compra


    def procesar_pago(self):
        if not isinstance(self.cantidad, int) or isinstance(self.cantidad, bool) or self.cantidad <= 0:
            raise ValueError("La cantidad de productos debe ser un entero mayor que cero.")
        if not isinstance(self.total, (int, float)) or self.total <= 0:
            raise ValueError("El total de la compra debe ser mayor que cero.")
        if not isinstance(self.metodo_pago, str) or not self.metodo_pago.strip():
            raise ValueError("Debe especificar un método de pago.")
        if str(self.estado_compra).casefold() == "pagada":
            return False
        self.estado_compra="pagada"
        print(f"Monto total: {self.total}")
        print(f"Metodo de pago: {self.metodo_pago}")
        return True

