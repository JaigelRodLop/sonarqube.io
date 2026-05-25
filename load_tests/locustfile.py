from locust import HttpUser, task, between

class PedidoUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def crear_pedido(self):
        self.client.post("/crear-pedido", {
            "cliente": "Jairo",
            "producto": "Pizza",
            "cantidad": 2
        })