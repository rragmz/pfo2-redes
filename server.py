from flask import Flask, request, jsonify
import sqlite3
import bcrypt

app = Flask(__name__)
DB_NAME = "database.db"

# Crear la base de datos si no existe
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

# ****** RUTAS ******
# Ruta registro
@app.route("/registro", methods=["POST"])
def registro():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON inválido o faltante"}), 400
    usuario = data.get("usuario")
    password = data.get("contraseña")

    if not usuario or not password:
        return jsonify({"error": "Faltan datos"}), 400

    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO usuarios (usuario, password) VALUES (?, ?)",
            (usuario, hashed_password)
        )

        conn.commit()
        conn.close()

        return jsonify({"mensaje": "El usuario fue registrado correctamente"}), 200

    except sqlite3.IntegrityError:
        return jsonify({"error": "El usuario ya existe"}), 400


# Ruta login/autenticación
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON inválido"}), 400
    usuario = data.get("usuario")
    password = data.get("contraseña")
    if not usuario or not password:
        return jsonify({"error": "Faltan datos"}), 400
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM usuarios WHERE usuario = ?",
        (usuario,)
    )

    result = cursor.fetchone()
    conn.close()

    if result and bcrypt.checkpw(password.encode('utf-8'), result[0]):
        return jsonify({"mensaje": "¡Bienvenido! Login correcto"}), 200
    else:
        return jsonify({"error": "ERROR. Credenciales inválidas"}), 400


# Ruta a tareas
@app.route("/tareas", methods=["GET"])
def tareas():
    return """
    <!DOCTYPE html>
    <html lang="es">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Gestión de Tareas</title>
        <style>
            body {
                height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: system-ui, sans-serif;
                background-color: #b8cfbf;
                margin: 0;
            }

            .card {
                background: white;
                padding: 2.5em;
                border-radius: 16px;
                box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
                max-width: 500px;
                width: 90%;
            }

            h1 {
                color: #007942;
                margin-bottom: 0.5em;
            }

            p {
                color: #444;
                margin-bottom: 1.5em;
            }

            .endpoint {
                background: #f4f4f4;
                padding: 0.8em;
                border-radius: 8px;
                margin-bottom: 0.8em;
                font-family: monospace;
            }

            .method {
                font-weight: bold;
                color: #007942;
            }

            .example {
                font-style: italic;
                font-family: monospace;
                font-weight: bold;
            }
        </style>
    </head>

    <body>
        <div class="card">
            <h1>Gestión de Tareas</h1>
            <p>Para interactuar con la API utilice los siguientes endpoints disponibles:</p>

            <div class="endpoint">
                <span class="method">POST</span> /registro
                <p>Ejemplo de registro:</p>
                <p class="example">
                    {"usuario": "rocio", "contraseña": "1234"}
                </p>
            </div>

            <div class="endpoint">
                <span class="method">POST</span> /login
                <p>Ejemplo de login:</p>
                <p class="example">
                    {"usuario": "rocio", "contraseña": "1234"}
                </p>
            </div>

            <div class="endpoint">
                <span class="method">GET</span> /tareas
            </div>
        </div>
    </body>

    </html>
    """


# Main
if __name__ == "__main__":
    init_db()
    app.run(debug=True)