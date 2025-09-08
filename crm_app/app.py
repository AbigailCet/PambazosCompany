# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from cliente import ClienteManager

app = Flask(__name__)
app.secret_key = "secreto"  # para mensajes flash

manager = ClienteManager()

@app.route("/")
def home():
    return redirect(url_for("nuevo_cliente"))

@app.route("/nuevo", methods=["GET", "POST"])
def nuevo_cliente():
    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        telefono = request.form["telefono"]
        solicitud = request.form["solicitud"]
        cliente_id = manager.crear_cliente(nombre, correo, telefono, solicitud)
        if cliente_id:
            flash("✅ Cliente creado con éxito.", "success")
            return redirect(url_for("ver_cliente", cliente_id=cliente_id))
        else:
            flash("❌ Error al crear cliente. Revisa los datos.", "error")
    return render_template("nuevo.html")

@app.route("/cliente/<int:cliente_id>", methods=["GET", "POST"])
def ver_cliente(cliente_id):
    cliente = manager.obtener_cliente(cliente_id)
    datos = cliente.obtener_datos()
    if not datos:
        return "Cliente no encontrado", 404

    if request.method == "POST":
        comentario = request.form["comentario"]
        if cliente.agregar_comentario(comentario):
            flash("Comentario agregado.", "success")
        else:
            flash("Error al agregar comentario.", "error")
        return redirect(url_for("ver_cliente", cliente_id=cliente_id))

    return render_template("cliente.html", datos=datos)

if __name__ == "__main__":
    app.run(debug=True)
