class Reseña:
    def __init__(self, resena, enunciado, puntuacion,
                  texto, id_producto, id_cliente,
                estado_moderacion, compra_verificada,
                votos_utiles, fecha_resena):
        self.resena=resena
        self.enunciado=enunciado
        self.puntuacion=puntuacion
        self.texto=texto
        self.id_producto=id_producto
        self.id_cliente=id_cliente
        self.estado_moderacion=estado_moderacion
        self.compra_verificada=compra_verificada
        self.votos_utiles=votos_utiles
        self.fecha_resena=resena

    def realizar_resena(self):
        pass

    def marcar_util(self):
        pass
