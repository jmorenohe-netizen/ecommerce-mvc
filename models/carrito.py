from typing import List
from models.producto import Producto


class ItemCarrito:
    def __init__(self, producto: Producto, cantidad: int):
        self.producto: Producto = producto
        self.cantidad: int = int(cantidad)
        self.subtotal: float = self.calcular_subtotal()

    def calcular_subtotal(self) -> float:
        self.subtotal = self.producto.precio * self.cantidad
        return self.subtotal

    def to_dict(self) -> dict:
        return {
            "producto": self.producto.to_dict(),
            "cantidad": self.cantidad,
            "subtotal": self.subtotal
        }

    @classmethod
    def from_dict(cls, data: dict):
        producto = Producto.from_dict(data["producto"])
        return cls(producto=producto, cantidad=int(data["cantidad"]))


class Carrito:
    def __init__(self, id: str = "", id_usuario: str = ""):
        self.id: str = str(id)
        self.id_usuario: str = str(id_usuario)
        self.items: List[ItemCarrito] = []
        self.total_productos: int = 0

    def agregar_item(self, producto: Producto, cantidad: int) -> bool:
        if producto.stock >= cantidad and cantidad > 0:
            item = ItemCarrito(producto, cantidad)
            self.items.append(item)
            self.total_productos = sum(i.cantidad for i in self.items)
            return True
        return False

    def valor_total(self, descuento: int = 0) -> int:
        total = sum(item.calcular_subtotal() for item in self.items)
        return int(total) - descuento

    def actualizar_orden(self, confirmar: bool) -> str:
        if confirmar and len(self.items) > 0:
            self.total_productos = sum(item.cantidad for item in self.items)
            return f"Orden actualizada con {self.total_productos} productos."
        return "La orden no fue confirmada o el carrito está vacío."

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "id_usuario": self.id_usuario,
            "items": [item.to_dict() for item in self.items],
            "total_productos": self.total_productos
        }

    @classmethod
    def from_dict(cls, data: dict):
        carrito = cls(
            id=data.get("id", ""),
            id_usuario=data.get("id_usuario", "")
        )
        carrito.items = [ItemCarrito.from_dict(i) for i in data.get("items", [])]
        carrito.total_productos = sum(i.cantidad for i in carrito.items)
        return carrito
