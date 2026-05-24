import time
from orders.models import Pedido

pedidos = []

def crear_pedido(cliente, producto, cantidad):
    pedido_id = f"PED-{int(time.time())}"
    nuevo = Pedido(pedido_id, cliente, producto, cantidad)
    pedidos.append(nuevo)
    return pedido_id

def listar_pedidos():
    return pedidos
