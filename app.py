from flask import Flask, render_template, request, redirect, url_for
from orders.service import crear_pedido, listar_pedidos

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/crear-pedido", methods=["POST"])
def crear():
    cliente = request.form["cliente"]
    producto = request.form["producto"]
    cantidad = int(request.form["cantidad"])
    crear_pedido(cliente, producto, cantidad)
    return redirect(url_for("listar"))

@app.route("/pedidos.html")
def listar():
    pedidos = listar_pedidos()
    return render_template("pedidos.html", pedidos=pedidos)

if __name__ == "__main__":
    app.run(debug=True)
 