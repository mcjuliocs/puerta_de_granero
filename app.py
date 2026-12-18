import time
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

CLAVE_SECRETA = "ironman2026"
intentos_fallidos = 0
bloqueado_hasta = 0

# Lista donde el servidor guarda los mensajes de los visitantes
comentarios = ["Nadie entra sin autorización."]

@app.route("/")
def inicio():
    # Ahora le pasamos la lista de comentarios a la página HTML
    return render_template("index.html", comentarios=comentarios)

@app.route("/verificar", methods=["POST"])
def verificar():
    global intentos_fallidos, bloqueado_hasta

    if time.time() < bloqueado_hasta:
        segundos_restantes = int(bloqueado_hasta - time.time())
        return jsonify({
            "acceso": False, 
            "mensaje": f"Sistema bloqueado. Espera {segundos_restantes}s."
        }), 429

    datos = request.get_json()
    intento = datos.get("clave", "")

    if intento == CLAVE_SECRETA:
        intentos_fallidos = 0
        return jsonify({"acceso": True, "mensaje": "Bienvenido, Stark."})
    else:
        intentos_fallidos += 1
        if intentos_fallidos >= 3:
            bloqueado_hasta = time.time() + 30
            intentos_fallidos = 0
            return jsonify({
                "acceso": False, 
                "mensaje": "¡Demasiados intentos! Bloqueado por 30 segundos."
            }), 429

        return jsonify({
            "acceso": False, 
            "mensaje": f"Clave incorrecta. Intento {intentos_fallidos} de 3."
        })

# NUEVA RUTA: Recibe un comentario y lo guarda en la bitácora
@app.route("/comentar", methods=["POST"])
def comentar():
    datos = request.get_json()
    texto = datos.get("texto", "")
    if texto:
        comentarios.append(texto)
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True)