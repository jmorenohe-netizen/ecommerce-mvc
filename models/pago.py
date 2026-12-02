class Pago:
    def __init__(self, id_pago: str, id_pedido: str, metodo: str, monto: float, fecha_pago: str, estado_pago: str):
        self._id = str(id_pago)
        self.id_pedido = str(id_pedido)
        self.metodo = metodo  # Tarjeta, PSE, Efectivo, Transferencia
        self.monto = float(monto)
        self.fecha_pago = fecha_pago
        self.estado_pago = estado_pago  # Aprobado, Pendiente, Rechazado

    @property
    def id(self):
        return self._id

    def to_dict(self):
        return {
            "id": self._id,
            "id_pedido": self.id_pedido,
            "metodo": self.metodo,
            "monto": self.monto,
            "fecha_pago": self.fecha_pago,
            "estado_pago": self.estado_pago
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id_pago=data["id"],
            id_pedido=data["id_pedido"],
            metodo=data["metodo"],
            monto=data["monto"],
            fecha_pago=data["fecha_pago"],
            estado_pago=data["estado_pago"]
        )