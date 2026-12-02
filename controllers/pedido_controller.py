from models.pedido import Pedido
from controllers.json_manager import JsonManager

RUTA_JSON = "data/pedidos.json"

class PedidoController:
    @staticmethod
    def listar_todos():
        datos = JsonManager.leer_datos(RUTA_JSON)
        return [Pedido.from_dict(item) for item in datos]

    @staticmethod
    def obtener_por_id(id_pedido):
        return next((p for p in PedidoController.listar_todos() if p.id == id_pedido), None)

    @staticmethod
    def crear(pedido: Pedido):
        datos = JsonManager.leer_datos(RUTA_JSON)
        datos.append(pedido.to_dict())
        JsonManager.guardar_datos(RUTA_JSON, datos)

    @staticmethod
    def actualizar(id_pedido, id_usuario, fecha, estado, total):
        pedidos = PedidoController.listar_todos()
        for p in pedidos:
            if p.id == id_pedido:
                p.id_usuario = str(id_usuario)
                p.fecha = fecha
                p.estado = estado
                p.total = float(total)
        JsonManager.guardar_datos(RUTA_JSON, [p.to_dict() for p in pedidos])

    @staticmethod
    def eliminar(id_pedido):
        pedidos = PedidoController.listar_todos()
        filtrados = [p.to_dict() for p in pedidos if p.id != id_pedido]
        JsonManager.guardar_datos(RUTA_JSON, filtrados)