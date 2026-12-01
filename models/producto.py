from typing import List


class Producto:
    def __init__(self, id: str, nombre: str, descripcion: str, precio: float, stock: int):
        
        self.id: str = id
        self.nombre: str = nombre
        self.descripcion: str = descripcion
        self.precio: float = precio
        self.stock: int = stock

    def contar(self, cantidad: int = 0) -> int:
        
        return self.stock - cantidad if cantidad <= self.stock else 0
