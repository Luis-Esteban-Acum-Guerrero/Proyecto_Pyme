class Compra:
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
        for n in range(self.cantidad):
            pass
        print(f"Monto total: {self.total}")
        print(f"Metodo de pago: {self.metodo_pago}")

