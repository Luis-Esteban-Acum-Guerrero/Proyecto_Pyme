from producto import Producto
from usuario import Usuario

class Consulta:
    # Representa una pregunta de un usuario y su respuesta asociada.
    def __init__(self, id: int, asunto: str, id_producto: int, id_usuario: int,
                 fecha: str, mensaje: str, estado: str, respuesta: str,
                  fecha_respuesta: str, tipo_consulta: str):
        self._id=id
        self.asunto=asunto
        self._id_producto=id_producto
        self._id_usuario=id_usuario
        self._fecha=fecha
        self.mensaje=mensaje
        self.__estado=estado
        self.__respuesta=respuesta
        self.__fecha_respuesta=fecha_respuesta
        self.tipo_consulta=tipo_consulta

    def realizar_consulta(self):
        # Una consulta válida se crea con estado pendiente de respuesta.
        if not isinstance(self.asunto, str) or not self.asunto.strip():
            raise ValueError("El asunto de la consulta no puede estar vacío.")
        if not isinstance(self.mensaje, str) or not self.mensaje.strip():
            raise ValueError("El mensaje de la consulta no puede estar vacío.")
        self.__estado="pendiente"
        return self

    def registrar_respuesta(self, respuesta: str):
        # Permite registrar una respuesta a la consulta, cambiando su estado a respondida.
        if not isinstance(respuesta, str) or not respuesta.strip():
            raise ValueError("La respuesta no puede estar vacía.")
        self.__respuesta=respuesta
        self.__estado="respondida"
        return self

