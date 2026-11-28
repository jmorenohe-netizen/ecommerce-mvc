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

# ================= PERSONA 3: CARRITOS =================

# ================= PERSONA 4: PEDIDOS, PAGOS Y ENTREGAS =================

if __name__ == "__main__":
    app.run(debug=True)