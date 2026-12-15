from datetime import datetime

from .usuario import Usuario

class Administrador(Usuario):
    # Un administrador es un usuario con permisos de gestión de empresa y consultas.
    def __init__(self, id, nombre, contrasena, contacto, fecha_creacion, n_consultas, n_resenas, cuenta_verificada, correo, estado_activo, empresa):
        super().__init__(id, nombre, contrasena, contacto, fecha_creacion, n_consultas, n_resenas, cuenta_verificada, correo, estado_activo)
        self.empresa = empresa

    def actualizar_acceso(self, usuario, estado=None):
        # Reutiliza el cambio de estado definido para cualquier usuario.
        return usuario.cambiar_estado(estado)

    def responder_reseña(self, resena, respuesta):
        if not isinstance(respuesta, str) or not respuesta.strip():
            raise ValueError("La respuesta no puede estar vacía.")
        resena.respuesta_administrador=respuesta.strip()
        return resena

    def responder_consulta(self, consulta, respuesta, fecha_respuesta=None):
        if not isinstance(respuesta, str) or not respuesta.strip():
            raise ValueError("La respuesta no puede estar vacía.")
        consulta.respuesta=respuesta.strip()
        consulta.tipo_respuesta=consulta.respuesta
        # Si no se entrega fecha, registra la hora actual en formato ISO.
        consulta.fecha_respuesta=fecha_respuesta or datetime.now().isoformat(timespec="seconds")
        consulta.estado="respondida"
        return consulta
