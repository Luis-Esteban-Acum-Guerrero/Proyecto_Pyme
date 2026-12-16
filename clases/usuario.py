from datetime import datetime

class Usuario:
    def __init__(self, id, nombre, contrasena,
                  contacto, fecha_creacion, n_consultas,
                  n_resenas, cuenta_verificada, correo,
                  estado_activo):
        self.__id=id
        self.nombre=nombre
        self.__contrasena=contrasena
        self.contacto=contacto
        self._fecha_creacion=fecha_creacion
        self._n_consultas=n_consultas
        self._n_resenas=n_resenas
        self._cuenta_verificada=cuenta_verificada
        self.correo=correo
        self._estado_activo=estado_activo

    def inicio_sesion(self):
        pass

    def cierre_sesion(self):
        pass

    def solicitud_salida(self):
        pass

    def cambiar_estado(self):
        pass