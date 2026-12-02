from models.pago import Pago
from controllers.json_manager import JsonManager

RUTA_JSON = "data/pagos.json"

class PagoController:
    @staticmethod
    def listar_todos():
        datos = JsonManager.leer_datos(RUTA_JSON)
        return [Pago.from_dict(item) for item in datos]

    @staticmethod
    def obtener_por_id(id_pago):
        return next((p for p in PagoController.listar_todos() if p.id == id_pago), None)

    @staticmethod
    def crear(pago: Pago):
        datos = JsonManager.leer_datos(RUTA_JSON)
        datos.append(pago.to_dict())
        JsonManager.guardar_datos(RUTA_JSON, datos)

    @staticmethod
    def actualizar(id_pago, id_pedido, metodo, monto, fecha_pago, estado_pago):
        pagos = PagoController.listar_todos()
        for p in pagos:
            if p.id == id_pago:
                p.id_pedido = str(id_pedido)
                p.metodo = metodo
                p.monto = float(monto)
                p.fecha_pago = fecha_pago
                p.estado_pago = estado_pago
        JsonManager.guardar_datos(RUTA_JSON, [p.to_dict() for p in pagos])

    @staticmethod
    def eliminar(id_pago):
        pagos = PagoController.listar_todos()
        filtrados = [p.to_dict() for p in pagos if p.id != id_pago]
        JsonManager.guardar_datos(RUTA_JSON, filtrados)