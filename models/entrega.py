class Entrega:
    def __init__(self, id_entrega: str, id_pedido: str, direccion_envio: str, transportadora: str, guia: str, estado_entrega: str):
        self._id = str(id_entrega)
        self.id_pedido = str(id_pedido)
        self.direccion_envio = direccion_envio
        self.transportadora = transportadora
        self.guia = guia
        self.estado_entrega = estado_entrega  # En preparación, En camino, Entregado, Novedad

    @property
    def id(self):
        return self._id

    def to_dict(self):
        return {
            "id": self._id,
            "id_pedido": self.id_pedido,
            "direccion_envio": self.direccion_envio,
            "transportadora": self.transportadora,
            "guia": self.guia,
            "estado_entrega": self.estado_entrega
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id_entrega=data["id"],
            id_pedido=data["id_pedido"],
            direccion_envio=data["direccion_envio"],
            transportadora=data["transportadora"],
            guia=data["guia"],
            estado_entrega=data["estado_entrega"]
        )