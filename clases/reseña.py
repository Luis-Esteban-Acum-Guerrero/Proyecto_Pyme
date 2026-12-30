from producto import Producto
from usuario import Usuario

class Reseña:
    # Representa la valoración de un producto y la utilidad que recibe de otros usuarios.
    def __init__(self, id: int, enunciado: str, puntuacion: int,
                  texto: str, id_producto: int, id_cliente: int,
                  estado_moderacion: str, compra_verificada: bool,
                  votos_utiles: int, fecha_resena: str):
        self._id=id
        self.enunciado=enunciado
        self.puntuacion=puntuacion
        self.texto=texto
        self._id_producto=id_producto
        self._id_cliente=id_cliente
        self.__estado_moderacion=estado_moderacion
        self.__compra_verificada=compra_verificada
        self.votos_utiles=votos_utiles
        self.__fecha_resena=fecha_resena
        self._respuesta_administrador=None

    def realizar_resena(self):
        # La valoración queda pendiente para revisión antes de publicarse.
        if not isinstance(self.puntuacion, (int, float)) or not 1 <= self.puntuacion <= 5:
            raise ValueError("La puntuación debe estar entre 1 y 5.")
        if not isinstance(self.texto, str) or not self.texto.strip():
            raise ValueError("El texto de la reseña no puede estar vacío.")
        self.__estado_moderacion="pendiente"
        return self

    def marcar_util(self):
        # Permite a otros usuarios marcar la reseña como útil, incrementando el contador de votos útiles.
        if not isinstance(self.votos_utiles, int) or self.votos_utiles < 0:
            raise ValueError("El número de votos útiles debe ser un entero no negativo.")
        self.votos_utiles+=1
        return self.votos_utiles
