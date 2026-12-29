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
        self.estado_activo=estado_activo
        self.sesion_activa=False
        self.solicitud_salida_pendiente=False

    def inicio_sesion(self, correo, contrasena):
        if not self.estado_activo or correo != self.correo or contrasena != self.contrasena:
            return False
        self.sesion_activa=True
        return True

    def cierre_sesion(self):
        self.sesion_activa=False
        return True

    def solicitud_salida(self):
        self.solicitud_salida_pendiente=True
        return True

    def cambiar_estado(self, estado=None):
        if estado is None:
            self.estado_activo=not self.estado_activo
        elif isinstance(estado, bool):
            self.estado_activo=estado
        else:
            raise TypeError("El estado debe ser un valor booleano.")
        return self.estado_activo