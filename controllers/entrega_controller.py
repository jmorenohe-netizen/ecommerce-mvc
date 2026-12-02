from models.entrega import Entrega
from controllers.json_manager import JsonManager

RUTA_JSON = "data/entregas.json"

class EntregaController:
    @staticmethod
    def listar_todos():
        datos = JsonManager.leer_datos(RUTA_JSON)
        return [Entrega.from_dict(item) for item in datos]

    @staticmethod
    def obtener_por_id(id_entrega):
        return next((e for e in EntregaController.listar_todos() if e.id == id_entrega), None)

    @staticmethod
    def crear(entrega: Entrega):
        datos = JsonManager.leer_datos(RUTA_JSON)
        datos.append(entrega.to_dict())
        JsonManager.guardar_datos(RUTA_JSON, datos)

    @staticmethod
    def actualizar(id_entrega, id_pedido, direccion_envio, transportadora, guia, estado_entrega):
        entregas = EntregaController.listar_todos()
        for e in entregas:
            if e.id == id_entrega:
                e.id_pedido = str(id_pedido)
                e.direccion_envio = direccion_envio
                e.transportadora = transportadora
                e.guia = guia
                e.estado_entrega = estado_entrega
        JsonManager.guardar_datos(RUTA_JSON, [e.to_dict() for e in entregas])

    @staticmethod
    def eliminar(id_entrega):
        entregas = EntregaController.listar_todos()
        filtrados = [e.to_dict() for e in entregas if e.id != id_entrega]
        JsonManager.guardar_datos(RUTA_JSON, filtrados)