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
        self.estado=estado
        self.respuesta=respuesta
        self.tipo_respuesta=respuesta
        self.fecha_respuesta= fecha_respuesta
        self.tipo_consulta= tipo_consulta

    def realizar_consulta(self):
        if not isinstance(self.asunto, str) or not self.asunto.strip():
            raise ValueError("El asunto de la consulta no puede estar vacío.")
        if not isinstance(self.mensaje, str) or not self.mensaje.strip():
            raise ValueError("El mensaje de la consulta no puede estar vacío.")
        self.estado="pendiente"
        return self

