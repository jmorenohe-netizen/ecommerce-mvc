from models.usuario import Cliente, Vendedor
from controllers.json_manager import JsonManager

RUTA_JSON = "data/usuarios.json"

class UsuarioController:
    @staticmethod
    def listar_todos():
        datos = JsonManager.leer_datos(RUTA_JSON)
        usuarios = []
        for item in datos:
            if item.get("rol") == "vendedor":
                usuarios.append(Vendedor.from_dict(item))
            else:
                usuarios.append(Cliente.from_dict(item))
        return usuarios

    @staticmethod
    def listar_clientes():
        return [u for u in UsuarioController.listar_todos() if u.rol == "cliente"]

    @staticmethod
    def listar_vendedores():
        return [u for u in UsuarioController.listar_todos() if u.rol == "vendedor"]

    @staticmethod
    def obtener_por_id(id_usuario):
        return next((u for u in UsuarioController.listar_todos() if u.id == id_usuario), None)

    @staticmethod
    def crear(usuario):
        datos = JsonManager.leer_datos(RUTA_JSON)
        datos.append(usuario.to_dict())
        JsonManager.guardar_datos(RUTA_JSON, datos)

    @staticmethod
    def actualizar(id_usuario, nombre_usuario, direccion, celular, correo, rut):
        usuarios = UsuarioController.listar_todos()
        for u in usuarios:
            if u.id == id_usuario:
                u.nombre_usuario = nombre_usuario
                u._direccion = direccion
                u._celular = celular
                u._correo = correo
                u._rut = rut
        JsonManager.guardar_datos(RUTA_JSON, [u.to_dict() for u in usuarios])

    @staticmethod
    def eliminar(id_usuario):
        usuarios = UsuarioController.listar_todos()
        filtrados = [u.to_dict() for u in usuarios if u.id != id_usuario]
        JsonManager.guardar_datos(RUTA_JSON, filtrados)