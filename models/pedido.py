class Pedido:
    def __init__(self, id_pedido: str, id_usuario: str, fecha: str, estado: str, total: float):
        self._id = str(id_pedido)
        self.id_usuario = str(id_usuario)
        self.fecha = fecha
        self.estado = estado  # Pendiente, Pagado, Enviado, Entregado, Cancelado
        self.total = float(total)

    @property
    def id(self):
        return self._id

    def to_dict(self):
        return {
            "id": self._id,
            "id_usuario": self.id_usuario,
            "fecha": self.fecha,
            "estado": self.estado,
            "total": self.total
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id_pedido=data["id"],
            id_usuario=data["id_usuario"],
            fecha=data["fecha"],
            estado=data["estado"],
            total=data["total"]
        )