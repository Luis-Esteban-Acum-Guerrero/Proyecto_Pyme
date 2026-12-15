class Empresa:
    def __init__(self, id, rut, razon_social, nombre_fantasia, rubro, correo, telefono, direccion, fecha_registro, estado_activa):
        self.id = id
        self.rut = rut
        self.razon_social = razon_social
        self.nombre_fantasia = nombre_fantasia
        self.rubro = rubro
        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion 
        self.fecha_registro = fecha_registro
        self.estado_activa = estado_activa

    def registrar_empresa(self):
        self.estado_activa=True
        return self

    def gestionar_ganancias(self, compras):
        return sum(
            compra.total
            for compra in compras
            if str(compra.estado_compra).casefold() == "pagada"
        )