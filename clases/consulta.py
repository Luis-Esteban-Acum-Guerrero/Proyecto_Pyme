from datetime import datetime

class Consulta:
    def __init__(self, id, asunto, id_producto, id_usuario,
                 fecha, mensaje, estado, respuesta,
                  fecha_respuesta, tipo_consulta ):
        self.__id=id
        self.asunto=asunto
        self.__id_producto=id_producto
        self.__id_usuario=id_usuario
        self._fecha=fecha
        self.mensaje=mensaje
        self._estado=estado
        self._tipo_respuesta=respuesta
        self._fecha_respuesta= fecha_respuesta
        self.tipo_consulta= tipo_consulta

    def realizar_consulta(self):
        pass

