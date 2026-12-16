from administrador import Administrador

class Empresa:
    def __init__(self, id, rut, razon_social, nombre_fantasia, rubro, correo, telefono, direccion, fecha_registro, estado_activa):
        self.__id = id
        self.__rut = rut
        self.razon_social = razon_social
        self.nombre_fantasia = nombre_fantasia
        self.rubro = rubro
        self._correo = correo
        self._telefono = telefono
        self.direccion = direccion 
        self._fecha_registro = fecha_registro
        self._estado_activa = False

    def registrar_empresa(self):
        self._estado_activa=True
        return self

    def gestionar_ganancias(self, compras):
        return sum(
            compra.total
            for compra in compras
            if str(compra.estado_compra).casefold() == "pagada"
        )