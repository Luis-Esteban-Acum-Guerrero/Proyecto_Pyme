from administrador import Administrador

class Empresa:
    def __init__(self, id: int, rut: str, razon_social: str, nombre_fantasia: str, rubro: str, correo: str, telefono: str, direccion: str, fecha_registro: str, estado_activa: bool):
        self._id = id
        self._rut = rut
        self.razon_social = razon_social
        self.nombre_fantasia = nombre_fantasia
        self.rubro = rubro
        self.__correo_contacto = correo
        self.__telefono = telefono
        self.direccion = direccion 
        self.__fecha_registro = fecha_registro
        self.__estado_activa = False

    def registrar_empresa(self):
        # Una empresa recién registrada se crea con estado inactivo hasta que un administrador lo cambie.
        self.__estado_activa=True
        return self

    def gestionar_ganancias(self, compras):
        # Calcula las ganancias de la empresa sumando el total de todas las compras pagadas
        return sum(
            compra.monto_total
            for compra in compras
            if str(compra.__estado_compra).casefold() == "pagada"
        )