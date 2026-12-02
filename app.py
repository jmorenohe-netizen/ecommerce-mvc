from flask import Flask, render_template, request, redirect, url_for
from models.usuario import Cliente, Vendedor
from controllers.usuario_controller import UsuarioController

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

# ================= PERSONA 1: USUARIOS =================
@app.route("/usuarios")
def listar_usuarios():
    usuarios = UsuarioController.listar_todos()
    return render_template("usuarios/listar.html", usuarios=usuarios)

@app.route("/usuarios/crear", methods=["GET", "POST"])
def crear_usuario():
    if request.method == "POST":
        rol = request.form["rol"]
        args = (
            request.form["id"],
            request.form["nombre_usuario"],
            request.form["direccion"],
            request.form["celular"],
            request.form["correo"],
            request.form["rut"]
        )
        nuevo = Vendedor(*args) if rol == "vendedor" else Cliente(*args)
        UsuarioController.crear(nuevo)
        return redirect(url_for("listar_usuarios"))
    return render_template("usuarios/crear.html")

@app.route("/usuarios/editar/<id>", methods=["GET", "POST"])
def editar_usuario(id):
    usuario = UsuarioController.obtener_por_id(id)
    if request.method == "POST":
        UsuarioController.actualizar(
            id,
            request.form["nombre_usuario"],
            request.form["direccion"],
            request.form["celular"],
            request.form["correo"],
            request.form["rut"]
        )
        return redirect(url_for("listar_usuarios"))
    return render_template("usuarios/editar.html", usuario=usuario)

@app.route("/usuarios/eliminar/<id>", methods=["POST"])
def eliminar_usuario(id):
    UsuarioController.eliminar(id)
    return redirect(url_for("listar_usuarios"))

# ================= PERSONA 2: PRODUCTOS =================
from models.producto import Producto
from controllers.producto_controller import ProductoController

@app.route("/productos")
def listar_productos():
    productos = ProductoController.listar_todos()
    return render_template("productos/listar.html", productos=productos)

@app.route("/productos/crear", methods=["GET", "POST"])
def crear_producto():
    if request.method == "POST":
        nuevo = Producto(
            request.form["id"],
            request.form["nombre"],
            request.form["descripcion"],
            request.form["precio"],
            request.form["stock"]
        )
        ProductoController.crear(nuevo)
        return redirect(url_for("listar_productos"))
    return render_template("productos/crear.html")

@app.route("/productos/editar/<id>", methods=["GET", "POST"])
def editar_producto(id):
    producto = ProductoController.obtener_por_id(id)
    if request.method == "POST":
        ProductoController.actualizar(
            id,
            request.form["nombre"],
            request.form["descripcion"],
            request.form["precio"],
            request.form["stock"]
        )
        return redirect(url_for("listar_productos"))
    return render_template("productos/editar.html", producto=producto)

@app.route("/productos/eliminar/<id>", methods=["POST"])
def eliminar_producto(id):
    ProductoController.eliminar(id)
    return redirect(url_for("listar_productos"))

# ================= PERSONA 3: CARRITOS =================
from models.carrito import Carrito
from controllers.carrito_controller import CarritoController

@app.route("/carritos")
def listar_carritos():
    carritos = CarritoController.listar_todos()
    return render_template("carritos/listar.html", carritos=carritos)

@app.route("/carritos/crear", methods=["GET", "POST"])
def crear_carrito():
    if request.method == "POST":
        nuevo = Carrito(
            request.form["id"],
            request.form["id_usuario"]
        )
        CarritoController.crear(nuevo)
        # Si seleccionaron un producto inicial al crear el carrito:
        id_producto = request.form.get("id_producto")
        cantidad = request.form.get("cantidad")
        if id_producto and cantidad:
            CarritoController.agregar_producto(nuevo.id, id_producto, int(cantidad))
        return redirect(url_for("listar_carritos"))
    clientes = UsuarioController.listar_clientes()
    productos = ProductoController.listar_todos()
    return render_template("carritos/crear.html", clientes=clientes, productos=productos)

@app.route("/carritos/editar/<id>", methods=["GET", "POST"])
def editar_carrito(id):
    carrito = CarritoController.obtener_por_id(id)
    if request.method == "POST":
        CarritoController.actualizar(id, request.form["id_usuario"])
        id_producto = request.form.get("id_producto")
        cantidad = request.form.get("cantidad")
        if id_producto and cantidad:
            CarritoController.agregar_producto(id, id_producto, int(cantidad))
        return redirect(url_for("listar_carritos"))
    clientes = UsuarioController.listar_clientes()
    productos = ProductoController.listar_todos()
    return render_template("carritos/editar.html", carrito=carrito, clientes=clientes, productos=productos)

@app.route("/carritos/<id_carrito>/eliminar-item/<id_producto>", methods=["POST"])
def eliminar_item_carrito(id_carrito, id_producto):
    CarritoController.eliminar_producto(id_carrito, id_producto)
    return redirect(url_for("editar_carrito", id=id_carrito))

@app.route("/carritos/eliminar/<id>", methods=["POST"])
def eliminar_carrito(id):
    CarritoController.eliminar(id)
    return redirect(url_for("listar_carritos"))

# ================= PERSONA 4: PEDIDOS, PAGOS Y ENTREGAS =================
from models.pedido import Pedido
from models.pago import Pago
from models.entrega import Entrega
from controllers.pedido_controller import PedidoController
from controllers.pago_controller import PagoController
from controllers.entrega_controller import EntregaController

# --- CRUD PEDIDOS ---
@app.route("/pedidos")
def listar_pedidos():
    pedidos = PedidoController.listar_todos()
    return render_template("pedidos/listar.html", pedidos=pedidos)

@app.route("/pedidos/crear", methods=["GET", "POST"])
def crear_pedido():
    if request.method == "POST":
        nuevo = Pedido(
            request.form["id"],
            request.form["id_usuario"],
            request.form["fecha"],
            request.form["estado"],
            request.form["total"]
        )
        PedidoController.crear(nuevo)
        return redirect(url_for("listar_pedidos"))
    clientes = UsuarioController.listar_clientes()
    return render_template("pedidos/crear.html", clientes=clientes)

@app.route("/pedidos/editar/<id>", methods=["GET", "POST"])
def editar_pedido(id):
    pedido = PedidoController.obtener_por_id(id)
    if request.method == "POST":
        PedidoController.actualizar(
            id,
            request.form["id_usuario"],
            request.form["fecha"],
            request.form["estado"],
            request.form["total"]
        )
        return redirect(url_for("listar_pedidos"))
    clientes = UsuarioController.listar_clientes()
    return render_template("pedidos/editar.html", pedido=pedido, clientes=clientes)

@app.route("/pedidos/eliminar/<id>", methods=["POST"])
def eliminar_pedido(id):
    PedidoController.eliminar(id)
    return redirect(url_for("listar_pedidos"))

# --- CRUD PAGOS ---
@app.route("/pagos")
def listar_pagos():
    pagos = PagoController.listar_todos()
    return render_template("pagos/listar.html", pagos=pagos)

@app.route("/pagos/crear", methods=["GET", "POST"])
def crear_pago():
    if request.method == "POST":
        nuevo = Pago(
            request.form["id"],
            request.form["id_pedido"],
            request.form["metodo"],
            request.form["monto"],
            request.form["fecha_pago"],
            request.form["estado_pago"]
        )
        PagoController.crear(nuevo)
        return redirect(url_for("listar_pagos"))
    pedidos = PedidoController.listar_todos()
    return render_template("pagos/crear.html", pedidos=pedidos)

@app.route("/pagos/editar/<id>", methods=["GET", "POST"])
def editar_pago(id):
    pago = PagoController.obtener_por_id(id)
    if request.method == "POST":
        PagoController.actualizar(
            id,
            request.form["id_pedido"],
            request.form["metodo"],
            request.form["monto"],
            request.form["fecha_pago"],
            request.form["estado_pago"]
        )
        return redirect(url_for("listar_pagos"))
    pedidos = PedidoController.listar_todos()
    return render_template("pagos/editar.html", pago=pago, pedidos=pedidos)

@app.route("/pagos/eliminar/<id>", methods=["POST"])
def eliminar_pago(id):
    PagoController.eliminar(id)
    return redirect(url_for("listar_pagos"))

# --- CRUD ENTREGAS ---
@app.route("/entregas")
def listar_entregas():
    entregas = EntregaController.listar_todos()
    return render_template("entregas/listar.html", entregas=entregas)

@app.route("/entregas/crear", methods=["GET", "POST"])
def crear_entrega():
    if request.method == "POST":
        nueva = Entrega(
            request.form["id"],
            request.form["id_pedido"],
            request.form["direccion_envio"],
            request.form["transportadora"],
            request.form["guia"],
            request.form["estado_entrega"]
        )
        EntregaController.crear(nueva)
        return redirect(url_for("listar_entregas"))
    pedidos = PedidoController.listar_todos()
    return render_template("entregas/crear.html", pedidos=pedidos)

@app.route("/entregas/editar/<id>", methods=["GET", "POST"])
def editar_entrega(id):
    entrega = EntregaController.obtener_por_id(id)
    if request.method == "POST":
        EntregaController.actualizar(
            id,
            request.form["id_pedido"],
            request.form["direccion_envio"],
            request.form["transportadora"],
            request.form["guia"],
            request.form["estado_entrega"]
        )
        return redirect(url_for("listar_entregas"))
    pedidos = PedidoController.listar_todos()
    return render_template("entregas/editar.html", entrega=entrega, pedidos=pedidos)

@app.route("/entregas/eliminar/<id>", methods=["POST"])
def eliminar_entrega(id):
    EntregaController.eliminar(id)
    return redirect(url_for("listar_entregas"))

if __name__ == "__main__":
    app.run(debug=True)
