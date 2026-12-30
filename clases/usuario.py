class Usuario:
    # Guarda la información básica y el estado de sesión de una cuenta.
    def __init__(self, id: int, nombre_usuario: str, contrasena: str,
                  contacto: str, fecha_creacion: str, n_consultas: int,
                  n_resenas: int, cuenta_verificada: bool, correo: str,
                  estado_activo: bool):
        self._id=id
        self.nombre_usuario=nombre_usuario
        self._contrasena=contrasena
        self.contacto=contacto
        self.__fecha_creacion=fecha_creacion
        self.__n_consultas=n_consultas
        self.__n_resenas=n_resenas
        self.__cuenta_verificada=cuenta_verificada
        self.correo=correo
        self.__estado_activo=estado_activo
        self.sesion_activa=False
        self.solicitud_eliminar_cuenta_pendiente=False

    def inicio_sesion(self, correo, contrasena):
        # Solo permite iniciar sesión a una cuenta activa con credenciales correctas.
        if not self.__estado_activo or correo != self.correo or contrasena != self._contrasena:
            return False
        self.sesion_activa=True
        return True

    def cierre_sesion(self):
        # Permite al usuario cerrar sesión
        self.sesion_activa=False
        return True

    def solicitud_eliminar_cuenta(self):
        # Permite al usuario solicitar la eliminacion de su cuenta, marcando la solicitud como pendiente.
        self.solicitud_eliminar_cuenta_pendiente=True
        return True

    def cambiar_estado(self, estado=None):
        # Si no se entrega un estado explícito, alterna el estado actual.
        if estado is None:
            self.__estado_activo=not self.__estado_activo
        elif isinstance(estado, bool):
            self.__estado_activo=estado
        else:
            raise TypeError("El estado debe ser un valor booleano.")
        return self.__estado_activo