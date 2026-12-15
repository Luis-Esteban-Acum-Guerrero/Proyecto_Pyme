from usuario import Usuario

class Administrador(Usuario):
    def __init__(self, id, nombre, contrasena, contacto, fecha_creacion, n_consultas, n_resenas, cuenta_verificada, correo, estado_activo, empresa):
        super().__init__(id, nombre, contrasena, contacto, fecha_creacion, n_consultas, n_resenas, cuenta_verificada, correo, estado_activo)
        self.empresa = False

    def actualizar_acceso():
        pass

    def responder_reseña():
        pass

    def responder_consulta():
        pass
