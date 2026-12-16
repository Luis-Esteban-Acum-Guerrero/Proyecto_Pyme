from producto import Producto
from usuario import Usuario

class Consulta:
    # Representa una pregunta de un usuario y su respuesta asociada.
    def __init__(self, id, asunto, id_producto, id_usuario,
                 fecha, mensaje, estado, respuesta,
                  fecha_respuesta, tipo_consulta ):
        self.id=id
        self.asunto=asunto
        self.id_producto=id_producto
        self.id_usuario=id_usuario
        self.fecha=fecha
        self.mensaje=mensaje
        self.estado=estado
        self.respuesta=respuesta
        self.tipo_respuesta=respuesta
        self.fecha_respuesta= fecha_respuesta
        self.tipo_consulta= tipo_consulta

    def realizar_consulta(self):
        # Una consulta válida se crea con estado pendiente de respuesta.
        if not isinstance(self.asunto, str) or not self.asunto.strip():
            raise ValueError("El asunto de la consulta no puede estar vacío.")
        if not isinstance(self.mensaje, str) or not self.mensaje.strip():
            raise ValueError("El mensaje de la consulta no puede estar vacío.")
        self.estado="pendiente"
        return self

