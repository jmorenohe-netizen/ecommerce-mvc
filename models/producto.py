from typing import List


class Producto:
    def __init__(self, id: str, nombre: str, descripcion: str, precio: float, stock: int):
        self.id: str = str(id)
        self.nombre: str = nombre
        self.descripcion: str = descripcion
        self.precio: float = float(precio)
        self.stock: int = int(stock)

    def contar(self, cantidad: int = 0) -> int:
        return self.stock - cantidad if cantidad <= self.stock else 0

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "precio": self.precio,
            "stock": self.stock
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            nombre=data["nombre"],
            descripcion=data["descripcion"],
            precio=float(data["precio"]),
            stock=int(data["stock"])
        )
