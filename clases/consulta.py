class Consulta:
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
        self.tipo_respuesta=respuesta
        self.fecha_respuesta= fecha_respuesta
        self.tipo_consulta= tipo_consulta

    def realizar_consulta(self):
        pass

