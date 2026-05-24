class Pedido:
    def __init__(self, pedido_id, cliente, producto, cantidad):
        self.id = pedido_id
        self.cliente = cliente
        self.producto = producto
        self.cantidad = cantidad

    def __str__(self):
        return f"Pedido {self.id}: {self.cliente} pidió {self.cantidad} {self.producto}(s)"
