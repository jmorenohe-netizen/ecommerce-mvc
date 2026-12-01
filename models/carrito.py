class ItemCarrito:
    def __init__(self, producto: Producto, cantidad: int):
        self.producto: Producto = producto
        self.cantidad: int = cantidad
        self.subtotal: float = self.calcular_subtotal()

    def calcular_subtotal(self) -> float:
        self.subtotal = self.producto.precio * self.cantidad
        return self.subtotal


class Carrito:
    def __init__(self):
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
