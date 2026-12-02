from models.producto import Producto
from controllers.json_manager import JsonManager

RUTA_JSON = "data/productos.json"


class ProductoController:
    @staticmethod
    def listar_todos():
        datos = JsonManager.leer_datos(RUTA_JSON)
        return [Producto.from_dict(item) for item in datos]

    @staticmethod
    def obtener_por_id(id_producto):
        return next((p for p in ProductoController.listar_todos() if p.id == id_producto), None)

    @staticmethod
    def crear(producto: Producto):
        datos = JsonManager.leer_datos(RUTA_JSON)
        datos.append(producto.to_dict())
        JsonManager.guardar_datos(RUTA_JSON, datos)

    @staticmethod
    def actualizar(id_producto, nombre, descripcion, precio, stock):
        productos = ProductoController.listar_todos()
        for p in productos:
            if p.id == id_producto:
                p.nombre = nombre
                p.descripcion = descripcion
                p.precio = float(precio)
                p.stock = int(stock)
        JsonManager.guardar_datos(RUTA_JSON, [p.to_dict() for p in productos])

    @staticmethod
    def eliminar(id_producto):
        productos = ProductoController.listar_todos()
        filtrados = [p.to_dict() for p in productos if p.id != id_producto]
        JsonManager.guardar_datos(RUTA_JSON, filtrados)
