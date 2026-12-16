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
        for n in range(self._cantidad):
            pass
        print(f"Monto total: {self._total}")
        print(f"Metodo de pago: {self.metodo_pago}")

