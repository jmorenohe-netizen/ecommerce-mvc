class Usuario:
    def __init__(self, id_usuario: str, nombre_usuario: str, direccion: str, celular: str, correo: str, rut: str):
        self._id = id_usuario
        self.nombre_usuario = nombre_usuario
        self._direccion = direccion
        self._celular = celular
        self._correo = correo
        self._rut = rut

    @property
    def id(self):
        return self._id

    def to_dict(self):
        return {
            "id": self._id,
            "nombre_usuario": self.nombre_usuario,
            "direccion": self._direccion,
            "celular": self._celular,
            "correo": self._correo,
            "rut": self._rut
        }


class Cliente(Usuario):
    def __init__(self, id_usuario: str, nombre_usuario: str, direccion: str, celular: str, correo: str, rut: str):
        super().__init__(id_usuario, nombre_usuario, direccion, celular, correo, rut)
        self.rol = "cliente"

    def to_dict(self):
        data = super().to_dict()
        data["rol"] = self.rol
        return data

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id_usuario=data["id"],
            nombre_usuario=data["nombre_usuario"],
            direccion=data["direccion"],
            celular=data["celular"],
            correo=data["correo"],
            rut=data["rut"]
        )


class Vendedor(Usuario):
    def __init__(self, id_usuario: str, nombre_usuario: str, direccion: str, celular: str, correo: str, rut: str):
        super().__init__(id_usuario, nombre_usuario, direccion, celular, correo, rut)
        self.rol = "vendedor"

    def to_dict(self):
        data = super().to_dict()
        data["rol"] = self.rol
        return data

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id_usuario=data["id"],
            nombre_usuario=data["nombre_usuario"],
            direccion=data["direccion"],
            celular=data["celular"],
            correo=data["correo"],
            rut=data["rut"]
        )