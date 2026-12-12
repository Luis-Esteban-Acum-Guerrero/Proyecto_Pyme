class Usuario:
    def __init__(self, id, nombre, contrasena,
                  contacto, fecha_creacion, n_consultas,
                  n_resenas, cuenta_verificada, correo,
                  estado_activo):
        self.id=id
        self.nombre=nombre
        self.contrasena=contrasena
        self.contacto=contacto
        self.fecha_creacion=fecha_creacion
        self.n_consultas=n_consultas
        self.n_resenas=n_resenas
        self.cuenta_verificada=cuenta_verificada
        self.correo=correo
        self.estado_activo=estado_activo

    def inicio_sesion(self):
        pass

    def cierre_sesion(self):
        pass

    def solicitud_salida(self):
        pass

    def cambiar_estado(self):
        pass