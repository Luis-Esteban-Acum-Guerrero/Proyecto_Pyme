class Compra:
    def __init__(self, productos, monto_neto, cantidad,
                  metodo_pago, iva, total, subtotal,
                  estado, fecha_compra):
        self.productos=productos
        self.monto_neto=monto_neto
        self.cantidad=cantidad
        self.metodo_pago=metodo_pago
        self.iva=iva
        self.total=total
        self.subtotal=subtotal
        self.estado=estado
        self.fecha_compra=fecha_compra

    def procesar_pago(self):
        for n in range(self.cantidad):
            pass
        print(f"Monto total: {self.total}")
        print(f"Metodo de pago: {self.metodo_pago}")

