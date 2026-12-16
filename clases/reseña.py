from datetime import datetime

class Reseña:
    def __init__(self, resena, enunciado, puntuacion,
                  texto, id_producto, id_cliente,
                estado_moderacion, compra_verificada,
                votos_utiles, fecha_resena):
        self._resena=resena
        self.enunciado=enunciado
        self.puntuacion=puntuacion
        self.texto=texto
        self.__id_producto=id_producto
        self.__id_cliente=id_cliente
        self._estado_moderacion=estado_moderacion
        self._compra_verificada=compra_verificada
        self._votos_utiles=votos_utiles
        self._fecha_resena=fecha_resena

    def realizar_resena(self):
        pass

    def marcar_util(self):
        pass
