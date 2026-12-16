from producto import Producto
from usuario import Usuario
from empresa import Empresa

class Compra:
    # Agrupa los productos, importes y estado de una compra.
    def __init__(self, id, productos, monto_neto, cantidad,
                  metodo_pago, iva, total, subtotal,
                  estado_compra,fecha_compra):
        self.id=id
        self.productos=productos
        self.monto_neto=monto_neto
        self.cantidad=cantidad
        self.metodo_pago=metodo_pago
        self.iva=iva
        self.total=total
        self.subtotal=subtotal
        self.estado_compra=estado_compra
        self.fecha_compra=fecha_compra


    def procesar_pago(self):
        # Evita marcar como pagada una compra inválida o duplicar un pago simulado.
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

