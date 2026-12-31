from producto import Producto
from usuario import Usuario

class Reseña:
    # Representa la valoración de un producto y la utilidad que recibe de otros usuarios.
    def __init__(self, id, enunciado, puntuacion,
                  texto, id_producto, id_cliente,
                estado_moderacion, compra_verificada,
                votos_utiles, fecha_resena, respuesta_administrador=None):
        self.__id=id
        self.enunciado=enunciado
        self.puntuacion=puntuacion
        self.texto=texto
        self.__id_producto=id_producto
        self.__id_cliente=id_cliente
        self._estado_moderacion=estado_moderacion
        self._compra_verificada=compra_verificada
        self.votos_utiles=votos_utiles
        self._fecha_resena=fecha_resena
        self.__respuesta_administrador=respuesta_administrador

    # La valoración queda pendiente para revisión antes de publicarse.
    def realizar_resena(self):
        if not isinstance(self.puntuacion, (int, float)) or not 1 <= self.puntuacion <= 5:
            raise ValueError("La puntuación debe estar entre 1 y 5.")
        if not isinstance(self.texto, str) or not self.texto.strip():
            raise ValueError("El texto de la reseña no puede estar vacío.")
        self.estado_moderacion="pendiente"
        return self

    def marcar_util(self):
        if not isinstance(self.votos_utiles, int) or self.votos_utiles < 0:
            raise ValueError("El número de votos útiles debe ser un entero no negativo.")
        self.votos_utiles+=1
        return self.votos_utiles
