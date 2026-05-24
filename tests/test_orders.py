from orders.service import crear_pedido

def test_crear_pedido_valido():
    pedido_id = crear_pedido("Cliente", "Hamburguesa", 1)
    assert pedido_id.startswith("PED-")

def test_crear_pedido_invalido():
    pedido_id = crear_pedido("", "Hamburguesa", 1)
    assert pedido_id == "Error: datos inválidos"