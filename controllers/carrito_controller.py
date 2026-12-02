from models.carrito import Carrito
from controllers.json_manager import JsonManager
from controllers.producto_controller import ProductoController

RUTA_JSON = "data/carritos.json"


class CarritoController:
    @staticmethod
    def listar_todos():
        datos = JsonManager.leer_datos(RUTA_JSON)
        return [Carrito.from_dict(item) for item in datos]

    @staticmethod
    def obtener_por_id(id_carrito):
        return next((c for c in CarritoController.listar_todos() if c.id == id_carrito), None)

    @staticmethod
    def crear(carrito: Carrito):
        datos = JsonManager.leer_datos(RUTA_JSON)
        datos.append(carrito.to_dict())
        JsonManager.guardar_datos(RUTA_JSON, datos)

    @staticmethod
    def actualizar(id_carrito, id_usuario):
        carritos = CarritoController.listar_todos()
        for c in carritos:
            if c.id == id_carrito:
                c.id_usuario = str(id_usuario)
        JsonManager.guardar_datos(RUTA_JSON, [c.to_dict() for c in carritos])

    @staticmethod
    def agregar_producto(id_carrito, id_producto, cantidad: int) -> bool:
        carritos = CarritoController.listar_todos()
        producto = ProductoController.obtener_por_id(id_producto)
        if not producto:
            return False

        agregado = False
        for c in carritos:
            if c.id == id_carrito:
                agregado = c.agregar_item(producto, int(cantidad))
                break

        if agregado:
            JsonManager.guardar_datos(RUTA_JSON, [c.to_dict() for c in carritos])
        return agregado

    @staticmethod
    def eliminar_producto(id_carrito, id_producto):
        carritos = CarritoController.listar_todos()
        for c in carritos:
            if c.id == id_carrito:
                c.items = [i for i in c.items if i.producto.id != id_producto]
                c.total_productos = sum(i.cantidad for i in c.items)
        JsonManager.guardar_datos(RUTA_JSON, [c.to_dict() for c in carritos])

    @staticmethod
    def eliminar(id_carrito):
        carritos = CarritoController.listar_todos()
        filtrados = [c.to_dict() for c in carritos if c.id != id_carrito]
        JsonManager.guardar_datos(RUTA_JSON, filtrados)
